import { useState } from 'react'

function App() {
  const [dbStatus] = useState<'connected' | 'checking'>('checking')
  const [backendStatus] = useState<'online' | 'offline' | 'checking'>('checking')

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col items-center justify-between p-6 md:p-12 font-sans selection:bg-purple-500/30 selection:text-purple-200">
      
      {/* Header */}
      <header className="w-full max-w-6xl flex justify-between items-center border-b border-slate-800 pb-6 mb-12">
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-violet-600 to-indigo-600 flex items-center justify-center font-bold text-white shadow-lg shadow-indigo-500/20">
            S
          </div>
          <span className="font-semibold text-lg tracking-wide bg-gradient-to-r from-slate-100 to-slate-400 bg-clip-text text-transparent">Project Skeleton</span>
        </div>
        <div className="flex items-center space-x-2 bg-slate-900 border border-slate-800 px-3 py-1.5 rounded-full text-xs text-slate-400">
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
          <span>Environment Ready</span>
        </div>
      </header>

      {/* Main Content */}
      <main className="w-full max-w-4xl flex-1 flex flex-col justify-center items-center text-center space-y-12">
        <div className="space-y-4">
          <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight bg-gradient-to-r from-white via-slate-200 to-slate-500 bg-clip-text text-transparent">
            React + FastAPI + PostgreSQL
          </h1>
          <p className="text-lg md:text-xl text-slate-400 max-w-2xl mx-auto font-light leading-relaxed">
            Khung sườn dự án đã được cài đặt và cấu hình thành công. Sẵn sàng cho việc phát triển sản phẩm của bạn.
          </p>
        </div>

        {/* Tech Stack Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 w-full max-w-5xl mt-6">
          
          {/* Frontend Card */}
          <div className="bg-slate-900/50 backdrop-blur-md border border-slate-800 hover:border-violet-500/50 rounded-2xl p-6 text-left transition-all duration-300 hover:translate-y-[-4px] hover:shadow-2xl hover:shadow-violet-500/5 flex flex-col justify-between group">
            <div>
              <div className="w-12 h-12 rounded-lg bg-violet-950/50 border border-violet-800/30 flex items-center justify-center mb-4 text-violet-400 group-hover:bg-violet-600 group-hover:text-white transition-colors duration-300">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                </svg>
              </div>
              <h3 className="font-bold text-lg text-slate-200 group-hover:text-white transition-colors duration-300">Frontend</h3>
              <p className="text-sm text-slate-400 mt-2 font-light leading-relaxed">
                React, Vite, TypeScript, TailwindCSS v4. Cấu hình HMR siêu tốc và tối ưu CSS.
              </p>
            </div>
            <div className="mt-6 pt-4 border-t border-slate-800 flex justify-between items-center text-xs">
              <span className="text-slate-500">Status</span>
              <span className="text-emerald-400 font-medium">Running (Vite v8)</span>
            </div>
          </div>

          {/* Backend Card */}
          <div className="bg-slate-900/50 backdrop-blur-md border border-slate-800 hover:border-indigo-500/50 rounded-2xl p-6 text-left transition-all duration-300 hover:translate-y-[-4px] hover:shadow-2xl hover:shadow-indigo-500/5 flex flex-col justify-between group">
            <div>
              <div className="w-12 h-12 rounded-lg bg-indigo-950/50 border border-indigo-800/30 flex items-center justify-center mb-4 text-indigo-400 group-hover:bg-indigo-600 group-hover:text-white transition-colors duration-300">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 12h14M5 12a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v4a2 2 0 01-2 2M5 12a2 2 0 00-2 2v4a2 2 0 002 2h14a2 2 0 002-2v-4a2 2 0 00-2-2m-2-4h.01M17 16h.01" />
                </svg>
              </div>
              <h3 className="font-bold text-lg text-slate-200 group-hover:text-white transition-colors duration-300">Backend</h3>
              <p className="text-sm text-slate-400 mt-2 font-light leading-relaxed">
                FastAPI, Python 3.11+, Pydantic. Tích hợp sẵn Swagger UI tương tác tiện lợi.
              </p>
            </div>
            <div className="mt-6 pt-4 border-t border-slate-800 flex justify-between items-center text-xs">
              <span className="text-slate-500">Status</span>
              <span className="text-indigo-400 font-medium">
                {backendStatus === 'checking' ? 'Ready to Start' : 'Online'}
              </span>
            </div>
          </div>

          {/* Database Card */}
          <div className="bg-slate-900/50 backdrop-blur-md border border-slate-800 hover:border-cyan-500/50 rounded-2xl p-6 text-left transition-all duration-300 hover:translate-y-[-4px] hover:shadow-2xl hover:shadow-cyan-500/5 flex flex-col justify-between group">
            <div>
              <div className="w-12 h-12 rounded-lg bg-cyan-950/50 border border-cyan-800/30 flex items-center justify-center mb-4 text-cyan-400 group-hover:bg-cyan-600 group-hover:text-white transition-colors duration-300">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4m0 5c0 2.21-3.582 4-8 4s-8-1.79-8-4" />
                </svg>
              </div>
              <h3 className="font-bold text-lg text-slate-200 group-hover:text-white transition-colors duration-300">Database</h3>
              <p className="text-sm text-slate-400 mt-2 font-light leading-relaxed">
                PostgreSQL 16, pgAdmin 8 chạy trực tiếp thông qua môi trường ảo hóa Docker.
              </p>
            </div>
            <div className="mt-6 pt-4 border-t border-slate-800 flex justify-between items-center text-xs">
              <span className="text-slate-500">Status</span>
              <span className="text-cyan-400 font-medium">
                {dbStatus === 'checking' ? 'Ready to Compose' : 'Connected'}
              </span>
            </div>
          </div>

        </div>

        {/* Action Info */}
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4 max-w-lg w-full text-sm font-mono text-slate-300">
          <p className="text-xs text-slate-500 mb-1">// Khởi chạy dự án</p>
          <p className="text-left"><span className="text-indigo-400">docker compose</span> up -d <span className="text-slate-500"># Start Database</span></p>
          <p className="text-left"><span className="text-indigo-400">cd</span> backend && <span className="text-indigo-400">uvicorn</span> app.main:app --reload <span className="text-slate-500"># Start API</span></p>
          <p className="text-left"><span className="text-indigo-400">cd</span> frontend && <span className="text-indigo-400">npm</span> run dev <span className="text-slate-500"># Start Frontend</span></p>
        </div>
      </main>

      {/* Footer */}
      <footer className="w-full max-w-6xl border-t border-slate-900 pt-6 mt-12 text-center text-xs text-slate-500">
        <p>&copy; {new Date().getFullYear()} Project Template. Created for development.</p>
      </footer>

    </div>
  )
}

export default App
