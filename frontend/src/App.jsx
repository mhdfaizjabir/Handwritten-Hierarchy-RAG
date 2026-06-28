import { useState, useEffect } from 'react'
import UploadPanel from './components/UploadPanel'
import ChatPanel from './components/ChatPanel'
import Header from './components/Header'

export default function App() {
  const [ingested, setIngested]     = useState(false)
  const [treeData, setTreeData]     = useState(null)
  const [llamaAvail, setLlamaAvail] = useState(false)

  useEffect(() => {
    fetch('/api/status')
      .then(r => r.json())
      .then(d => {
        setIngested(d.loaded)
        setLlamaAvail(d.llamaparse_available)
      })
      .catch(() => {})
  }, [])

  function handleIngested(data) {
    setIngested(true)
    setTreeData(data.tree ?? null)
  }

  async function handleReset() {
    await fetch('/api/reset', { method: 'DELETE' })
    setIngested(false)
    setTreeData(null)
  }

  return (
    <div className="flex flex-col h-screen overflow-hidden">
      <Header ingested={ingested} onReset={handleReset} />
      <div className="flex flex-1 overflow-hidden">
        <aside className="w-80 min-w-[320px] border-r border-slate-800 flex flex-col overflow-y-auto">
          <UploadPanel
            llamaAvail={llamaAvail}
            ingested={ingested}
            treeData={treeData}
            onIngested={handleIngested}
          />
        </aside>
        <main className="flex-1 flex flex-col overflow-hidden">
          <ChatPanel ingested={ingested} />
        </main>
      </div>
    </div>
  )
}
