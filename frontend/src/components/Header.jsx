import { Trash2 } from 'lucide-react'

export default function Header({ ingested, onReset }) {
  return (
    <header className="flex items-center justify-between px-6 py-3 border-b border-slate-800 bg-slate-950/80 backdrop-blur shrink-0">
      <div className="flex items-center gap-3">
        <span className="text-2xl">✍️</span>
        <div>
          <h1 className="text-base font-semibold text-slate-100 leading-tight">
            Handwritten Hierarchy RAG
          </h1>
          <p className="text-xs text-slate-500">
            Proxy-Pointer · Structure-aware retrieval
          </p>
        </div>
      </div>

      <div className="flex items-center gap-3">
        {ingested && (
          <span className="flex items-center gap-1.5 text-xs text-emerald-400 bg-emerald-400/10 px-2.5 py-1 rounded-full">
            <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
            Document loaded
          </span>
        )}
        {ingested && (
          <button
            onClick={onReset}
            className="flex items-center gap-1.5 text-xs text-slate-400 hover:text-red-400 transition-colors px-2.5 py-1.5 rounded-lg hover:bg-red-400/10"
          >
            <Trash2 size={13} />
            Reset
          </button>
        )}
      </div>
    </header>
  )
}
