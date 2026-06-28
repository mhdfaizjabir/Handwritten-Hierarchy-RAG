import { useState, useRef, useEffect } from 'react'
import { Send, Loader2, BookOpen, ChevronDown, ChevronUp } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math'
import 'katex/dist/katex.min.css'
import SourceCard from './SourceCard'

function UserBubble({ text }) {
  return (
    <div className="flex justify-end">
      <div className="max-w-[78%] bg-indigo-600 text-white rounded-2xl rounded-br-sm px-4 py-2.5 text-sm leading-relaxed shadow-lg shadow-indigo-900/30">
        {text}
      </div>
    </div>
  )
}

function InlineFigure({ rel, alt }) {
  const [errored, setErrored] = useState(false)
  if (errored) return null
  return (
    <figure className="rounded-xl overflow-hidden border border-slate-700/60 bg-slate-900/60">
      <img
        src={`/api/snippet/${rel}`}
        alt={alt}
        onError={() => setErrored(true)}
        className="max-w-full"
      />
      {alt && (
        <figcaption className="px-3 py-1.5 text-xs text-slate-400 border-t border-slate-700/40">
          {alt}
        </figcaption>
      )}
    </figure>
  )
}

function AssistantBubble({ text, sources, images }) {
  const [showSources, setShowSources] = useState(false)
  const figures = images?.length
    ? images
    : []
  const hasImages = figures.length > 0 || sources?.some(s => /!\[/.test(s.full_section || ''))

  return (
    <div className="flex gap-3">
      <div className="w-8 h-8 rounded-full bg-gradient-to-br from-indigo-600 to-purple-600 flex items-center justify-center shrink-0 mt-0.5 shadow-lg shadow-indigo-900/40">
        <span className="text-sm">✍️</span>
      </div>

      <div className="flex-1 min-w-0">
        <div className="prose-dark text-sm bg-slate-900/60 rounded-2xl rounded-tl-sm px-4 py-3 border border-slate-800/60 shadow-sm">
          <ReactMarkdown remarkPlugins={[remarkGfm, remarkMath]} rehypePlugins={[rehypeKatex]}>
            {text}
          </ReactMarkdown>
        </div>

        {figures.length > 0 && (
          <div className="mt-2 grid gap-2">
            {figures.map((f, i) => <InlineFigure key={i} rel={f.rel} alt={f.alt} />)}
          </div>
        )}

        {sources?.length > 0 && (
          <div className="mt-2">
            <button
              onClick={() => setShowSources(s => !s)}
              className="flex items-center gap-1.5 text-xs text-slate-500 hover:text-indigo-400 transition-colors px-1"
            >
              <BookOpen size={11} />
              <span>{showSources ? 'Hide' : 'Show'} {sources.length} source{sources.length > 1 ? 's' : ''}</span>
              {showSources ? <ChevronUp size={11} /> : <ChevronDown size={11} />}
              {hasImages && <span className="ml-1 text-amber-500/70">· includes diagrams</span>}
            </button>
            {showSources && (
              <div className="mt-2">
                {sources.map((s, i) => <SourceCard key={i} source={s} index={i} />)}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

function TypingIndicator() {
  return (
    <div className="flex gap-3">
      <div className="w-8 h-8 rounded-full bg-gradient-to-br from-indigo-600 to-purple-600 flex items-center justify-center shrink-0 shadow-lg shadow-indigo-900/40">
        <span className="text-sm">✍️</span>
      </div>
      <div className="bg-slate-900/60 border border-slate-800/60 rounded-2xl rounded-tl-sm px-4 py-3 flex items-center gap-1">
        {[0,1,2].map(i => (
          <span
            key={i}
            className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-bounce"
            style={{ animationDelay: `${i * 150}ms` }}
          />
        ))}
      </div>
    </div>
  )
}

export default function ChatPanel({ ingested }) {
  const [messages, setMessages] = useState([])
  const [input,    setInput]    = useState('')
  const [loading,  setLoading]  = useState(false)
  const bottomRef  = useRef(null)
  const textareaRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  async function send() {
    const q = input.trim()
    if (!q || loading) return
    setInput('')
    setMessages(m => [...m, { role: 'user', text: q }])
    setLoading(true)
    try {
      const res  = await fetch('/api/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: q }),
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Error')
      setMessages(m => [...m, { role: 'assistant', text: data.answer, sources: data.sources, images: data.images }])
    } catch (e) {
      setMessages(m => [...m, { role: 'assistant', text: `Error: ${e.message}`, sources: [] }])
    } finally {
      setLoading(false)
    }
  }

  function onKey(e) {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send() }
  }

  const SUGGESTIONS = [
    'Explain overfitting and how to address it',
    'What is the sigmoid function?',
    'Explain gradient descent',
    'What is regularization?',
  ]

  return (
    <div className="flex flex-col h-full">
      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-6 py-6 space-y-5">
        {messages.length === 0 && (
          <div className="flex flex-col items-center justify-center h-full gap-6">
            <div className="text-center">
              <div className="text-5xl mb-3">✍️</div>
              <p className="text-slate-400 text-sm font-medium">
                {ingested ? 'Ask anything about your document' : 'Upload a document to get started'}
              </p>
              <p className="text-slate-600 text-xs mt-1">Powered by Proxy-Pointer · LlamaParse · Groq</p>
            </div>
            {ingested && (
              <div className="grid grid-cols-2 gap-2 w-full max-w-lg">
                {SUGGESTIONS.map(s => (
                  <button
                    key={s}
                    onClick={() => { setInput(s); textareaRef.current?.focus() }}
                    className="text-left text-xs px-3 py-2.5 rounded-xl bg-slate-900 border border-slate-800 hover:border-indigo-500/50 hover:bg-indigo-500/5 text-slate-400 hover:text-slate-200 transition-all"
                  >
                    {s}
                  </button>
                ))}
              </div>
            )}
          </div>
        )}

        {messages.map((m, i) =>
          m.role === 'user'
            ? <UserBubble key={i} text={m.text} />
            : <AssistantBubble key={i} text={m.text} sources={m.sources} images={m.images} />
        )}

        {loading && <TypingIndicator />}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="px-6 pb-6 pt-3 border-t border-slate-800/50">
        <div className={`flex items-end gap-2 bg-slate-900 border rounded-2xl px-4 py-3 transition-all ${
          ingested
            ? 'border-slate-700 focus-within:border-indigo-500 focus-within:shadow-lg focus-within:shadow-indigo-900/20'
            : 'border-slate-800 opacity-40'
        }`}>
          <textarea
            ref={textareaRef}
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={onKey}
            disabled={!ingested || loading}
            rows={1}
            placeholder={ingested ? 'Ask about the document…  (Enter to send, Shift+Enter for new line)' : 'Ingest a document first'}
            className="flex-1 bg-transparent text-sm text-slate-200 placeholder-slate-600 resize-none focus:outline-none max-h-32 overflow-y-auto leading-relaxed"
          />
          <button
            onClick={send}
            disabled={!ingested || !input.trim() || loading}
            className="shrink-0 w-8 h-8 flex items-center justify-center rounded-xl bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 disabled:cursor-not-allowed transition-all hover:scale-105 active:scale-95"
          >
            {loading
              ? <Loader2 size={14} className="animate-spin text-white" />
              : <Send size={14} className="text-white" />}
          </button>
        </div>
        <p className="text-center text-xs text-slate-700 mt-2 select-none">
          Handwritten-Hierarchy-RAG · Proxy-Pointer architecture · Groq Llama 3.3 70B
        </p>
      </div>
    </div>
  )
}
