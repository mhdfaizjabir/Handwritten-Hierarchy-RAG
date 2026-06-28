import { useState } from 'react'
import { ChevronDown, ChevronRight, MapPin, Image as ImageIcon } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math'
import 'katex/dist/katex.min.css'

const LEVEL_COLORS = {
  '1': { border: 'border-blue-500',    text: 'text-blue-400',    bg: 'bg-blue-500/10',    badge: 'bg-blue-500/20 text-blue-300' },
  '2': { border: 'border-emerald-500', text: 'text-emerald-400', bg: 'bg-emerald-500/10', badge: 'bg-emerald-500/20 text-emerald-300' },
  '3': { border: 'border-amber-500',   text: 'text-amber-400',   bg: 'bg-amber-500/10',   badge: 'bg-amber-500/20 text-amber-300' },
}

function SnippetImage({ rel, alt }) {
  const [loaded,  setLoaded]  = useState(false)
  const [errored, setErrored] = useState(false)

  if (errored) return null

  return (
    <div className="my-3 rounded-xl overflow-hidden border border-slate-700/60 bg-slate-900/60">
      {!loaded && (
        <div className="flex items-center gap-2 px-4 py-3 text-xs text-slate-500">
          <ImageIcon size={13} className="animate-pulse" />
          Loading snippet…
        </div>
      )}
      <img
        src={`/api/snippet/${rel}`}
        alt={alt}
        onLoad={() => setLoaded(true)}
        onError={() => setErrored(true)}
        className={`max-w-full transition-opacity duration-300 ${loaded ? 'opacity-100' : 'opacity-0 h-0'}`}
        style={{ maxWidth: 480 }}
      />
      {loaded && alt && (
        <p className="px-3 py-1.5 text-xs text-slate-500 border-t border-slate-700/40 font-mono">
          {alt}
        </p>
      )}
    </div>
  )
}

const IMG_RE = /!\[([^\]]*)\]\(([^)]+)\)/g

function renderParts(text) {
  const parts = []
  let last = 0, m
  const re = /!\[([^\]]*)\]\(([^)]+)\)/g
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) parts.push({ type: 'md',  content: text.slice(last, m.index) })
    parts.push({ type: 'img', alt: m[1], rel: m[2] })
    last = m.index + m[0].length
  }
  if (last < text.length) parts.push({ type: 'md', content: text.slice(last) })
  return parts
}

export default function SourceCard({ source, index }) {
  const [open, setOpen] = useState(false)
  const level  = String(source.level || '1')
  const colors = LEVEL_COLORS[level] || LEVEL_COLORS['1']
  const parts  = open ? renderParts(source.full_section || '') : []
  const pct    = Math.round(Math.max(0, Math.min(1, source.score)) * 100)

  return (
    <div className={`border-l-2 ${colors.border} rounded-r-xl ${colors.bg} mb-2 overflow-hidden transition-all`}>
      {/* Header row */}
      <button
        onClick={() => setOpen(o => !o)}
        className="flex items-center gap-2 w-full px-3 py-2 text-left hover:bg-white/5 transition-colors group"
      >
        <MapPin size={11} className={`shrink-0 ${colors.text} opacity-70`} />
        <span className={`flex-1 text-xs font-mono truncate ${colors.text} opacity-90`}>
          {source.breadcrumb}
        </span>
        <span className={`text-xs px-1.5 py-0.5 rounded-full shrink-0 ${colors.badge}`}>
          {pct}%
        </span>
        {open
          ? <ChevronDown  size={12} className="shrink-0 text-slate-500" />
          : <ChevronRight size={12} className="shrink-0 text-slate-500" />}
      </button>

      {/* Content */}
      {open && (
        <div className="px-3 pb-3 pt-1 border-t border-white/5 space-y-1">
          {parts.map((p, i) =>
            p.type === 'img'
              ? <SnippetImage key={i} rel={p.rel} alt={p.alt} />
              : <div key={i} className="prose-dark text-xs">
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm, remarkMath]}
                    rehypePlugins={[rehypeKatex]}
                  >
                    {p.content}
                  </ReactMarkdown>
                </div>
          )}
        </div>
      )}
    </div>
  )
}
