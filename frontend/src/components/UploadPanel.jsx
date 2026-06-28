import { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, Loader2, ChevronRight, ChevronDown } from 'lucide-react'

function TreeNode({ node, depth = 0 }) {
  const [open, setOpen] = useState(depth < 2)
  const colors = ['text-blue-400', 'text-emerald-400', 'text-amber-400', 'text-purple-400']
  const color  = colors[(node.level - 1) % colors.length] || 'text-slate-400'
  const hasChildren = node.children?.length > 0

  return (
    <div style={{ paddingLeft: depth * 12 }}>
      <button
        className={`flex items-center gap-1 w-full text-left py-0.5 hover:text-slate-200 transition-colors text-xs ${color}`}
        onClick={() => hasChildren && setOpen(o => !o)}
      >
        {hasChildren
          ? (open ? <ChevronDown size={11} /> : <ChevronRight size={11} />)
          : <span className="w-[11px]" />}
        <span className="truncate">{node.title}</span>
      </button>
      {open && hasChildren && node.children.map((c, i) => (
        <TreeNode key={i} node={c} depth={depth + 1} />
      ))}
    </div>
  )
}

export default function UploadPanel({ llamaAvail, ingested, treeData, onIngested }) {
  const [tab,     setTab]     = useState('upload')   // 'upload' | 'markdown'
  const [engine,  setEngine]  = useState('auto')
  const [loading, setLoading] = useState(false)
  const [status,  setStatus]  = useState(null)
  const [mdText,  setMdText]  = useState('')
  const [mdName,  setMdName]  = useState('document')
  const [file,    setFile]    = useState(null)

  const onDrop = useCallback(accepted => {
    if (accepted[0]) setFile(accepted[0])
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { 'image/*': [], 'application/pdf': ['.pdf'] },
    multiple: false,
  })

  async function handleProcess() {
    if (!file) return
    setLoading(true)
    setStatus(null)
    const form = new FormData()
    form.append('file', file)
    form.append('engine', engine)
    try {
      const res  = await fetch('/api/ingest', { method: 'POST', body: form })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Error')
      setStatus({ ok: true, msg: `${data.sections} sections · ${data.chunks} chunks${data.pages > 1 ? ` · ${data.pages} pages` : ''}` })
      onIngested(data)
    } catch (e) {
      setStatus({ ok: false, msg: e.message })
    } finally {
      setLoading(false)
    }
  }

  async function handleMarkdown() {
    if (!mdText.trim()) return
    setLoading(true)
    setStatus(null)
    try {
      const res  = await fetch('/api/ingest/markdown', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: mdText, name: mdName }),
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Error')
      setStatus({ ok: true, msg: `${data.sections} sections · ${data.chunks} chunks` })
      onIngested(data)
    } catch (e) {
      setStatus({ ok: false, msg: e.message })
    } finally {
      setLoading(false)
    }
  }

  const isPdf = file?.name?.toLowerCase().endsWith('.pdf')

  return (
    <div className="flex flex-col h-full p-4 gap-4">
      <p className="text-xs font-medium text-slate-400 uppercase tracking-widest">
        Document Ingestion
      </p>

      {/* Tabs */}
      <div className="flex gap-1 bg-slate-900 rounded-lg p-1">
        {['upload', 'markdown'].map(t => (
          <button
            key={t}
            onClick={() => setTab(t)}
            className={`flex-1 text-xs py-1.5 rounded-md transition-colors font-medium capitalize ${
              tab === t
                ? 'bg-indigo-600 text-white'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            {t === 'upload' ? 'Upload File' : 'Paste Markdown'}
          </button>
        ))}
      </div>

      {tab === 'upload' ? (
        <>
          {/* Dropzone */}
          <div
            {...getRootProps()}
            className={`relative border-2 border-dashed rounded-xl p-6 text-center cursor-pointer transition-all ${
              isDragActive
                ? 'border-indigo-500 bg-indigo-500/10'
                : file
                ? 'border-emerald-600 bg-emerald-900/10'
                : 'border-slate-700 hover:border-slate-500 bg-slate-900/40'
            }`}
          >
            <input {...getInputProps()} />
            {file ? (
              <div className="flex flex-col items-center gap-2">
                <FileText size={28} className="text-emerald-400" />
                <span className="text-sm text-slate-200 font-medium truncate max-w-full px-2">
                  {file.name}
                </span>
                <span className="text-xs text-slate-500">
                  {(file.size / 1024).toFixed(1)} KB
                </span>
              </div>
            ) : (
              <div className="flex flex-col items-center gap-2 text-slate-500">
                <Upload size={28} />
                <p className="text-sm">Drop image or PDF here</p>
                <p className="text-xs">JPG, PNG, WEBP, PDF</p>
              </div>
            )}
          </div>

          {/* Engine selector — only for PDFs when LlamaParse is available */}
          {isPdf && llamaAvail && (
            <div className="flex flex-col gap-2">
              <p className="text-xs text-slate-400 font-medium">Processing engine</p>
              {[
                { val: 'llamaparse', label: 'LlamaParse', desc: 'Best for tables, diagrams, formulas' },
                { val: 'gpt4o',     label: 'GPT-4o Vision', desc: 'Best for handwriting' },
              ].map(opt => (
                <label
                  key={opt.val}
                  className={`flex items-start gap-3 p-3 rounded-lg border cursor-pointer transition-all ${
                    engine === opt.val
                      ? 'border-indigo-500 bg-indigo-500/10'
                      : 'border-slate-700 hover:border-slate-600'
                  }`}
                >
                  <input
                    type="radio"
                    name="engine"
                    value={opt.val}
                    checked={engine === opt.val}
                    onChange={() => setEngine(opt.val)}
                    className="mt-0.5 accent-indigo-500"
                  />
                  <div>
                    <p className="text-xs font-medium text-slate-200">{opt.label}</p>
                    <p className="text-xs text-slate-500">{opt.desc}</p>
                  </div>
                </label>
              ))}
            </div>
          )}

          <button
            onClick={handleProcess}
            disabled={!file || loading}
            className="flex items-center justify-center gap-2 w-full py-2.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 disabled:cursor-not-allowed transition-colors text-sm font-medium"
          >
            {loading ? <Loader2 size={15} className="animate-spin" /> : null}
            {loading ? 'Processing…' : 'Process Document'}
          </button>
        </>
      ) : (
        <>
          <input
            value={mdName}
            onChange={e => setMdName(e.target.value)}
            placeholder="Document name"
            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-200 placeholder-slate-600 focus:outline-none focus:border-indigo-500"
          />
          <textarea
            value={mdText}
            onChange={e => setMdText(e.target.value)}
            placeholder="# Heading 1&#10;## 1.1 Sub-heading&#10;Body text here…"
            className="flex-1 min-h-[160px] bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-300 placeholder-slate-600 focus:outline-none focus:border-indigo-500 resize-none"
          />
          <button
            onClick={handleMarkdown}
            disabled={!mdText.trim() || loading}
            className="flex items-center justify-center gap-2 w-full py-2.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 disabled:cursor-not-allowed transition-colors text-sm font-medium"
          >
            {loading ? <Loader2 size={15} className="animate-spin" /> : null}
            {loading ? 'Indexing…' : 'Ingest Markdown'}
          </button>
        </>
      )}

      {/* Status */}
      {status && (
        <div className={`text-xs px-3 py-2 rounded-lg ${
          status.ok ? 'bg-emerald-900/30 text-emerald-400 border border-emerald-800' : 'bg-red-900/30 text-red-400 border border-red-800'
        }`}>
          {status.ok ? '✓ ' : '✗ '}{status.msg}
        </div>
      )}

      {/* Skeleton tree */}
      {treeData && treeData.length > 0 && (
        <div className="flex-1 overflow-y-auto">
          <p className="text-xs font-medium text-slate-400 uppercase tracking-widest mb-2">
            Document Structure
          </p>
          <div className="bg-slate-900/60 rounded-lg p-3">
            {treeData.map((node, i) => (
              <TreeNode key={i} node={node} depth={0} />
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
