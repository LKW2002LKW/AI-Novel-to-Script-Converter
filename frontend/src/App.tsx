import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'

const queryClient = new QueryClient()

function Landing() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 text-white">
      <div className="container mx-auto px-4 py-16">
        <nav className="flex justify-between items-center mb-16">
          <h1 className="text-2xl font-bold">AI Script Studio</h1>
          <div className="space-x-4">
            <Link to="/login" className="px-4 py-2 rounded hover:bg-slate-700 transition">
              登录
            </Link>
            <Link to="/register" className="px-4 py-2 rounded bg-blue-600 hover:bg-blue-700 transition">
              注册
            </Link>
          </div>
        </nav>

        <main className="text-center max-w-3xl mx-auto">
          <h2 className="text-5xl font-bold mb-6">
            AI 小说转剧本
          </h2>
          <p className="text-xl text-slate-300 mb-8">
            将中文网络小说自动转换为结构化 YAML 剧本，分钟级生成初稿，极大降低创作门槛。
          </p>
          <Link
            to="/dashboard"
            className="inline-block px-8 py-3 rounded-lg bg-blue-600 hover:bg-blue-700 text-lg font-semibold transition"
          >
            开始使用
          </Link>
        </main>

        <section className="mt-24 grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="bg-slate-800 p-6 rounded-lg">
            <h3 className="text-lg font-semibold mb-2">智能转换</h3>
            <p className="text-slate-400">基于 Claude AI 的三阶段提示策略，确保角色一致性和剧情连贯性。</p>
          </div>
          <div className="bg-slate-800 p-6 rounded-lg">
            <h3 className="text-lg font-semibold mb-2">实时进度</h3>
            <p className="text-slate-400">SSE 流式推送转换进度，分章节逐步呈现，所见即所得。</p>
          </div>
          <div className="bg-slate-800 p-6 rounded-lg">
            <h3 className="text-lg font-semibold mb-2">标准化输出</h3>
            <p className="text-slate-400">YAML 格式剧本，支持在线编辑、版本管理和多格式导出。</p>
          </div>
        </section>
      </div>
    </div>
  )
}

function Login() {
  return (
    <div className="min-h-screen bg-slate-900 text-white flex items-center justify-center">
      <div className="bg-slate-800 p-8 rounded-lg w-full max-w-md">
        <h2 className="text-2xl font-bold mb-6 text-center">登录</h2>
        <p className="text-slate-400 text-center">功能开发中...</p>
        <Link to="/" className="block text-center text-blue-400 mt-4 hover:underline">返回首页</Link>
      </div>
    </div>
  )
}

function Dashboard() {
  return (
    <div className="min-h-screen bg-slate-900 text-white">
      <nav className="bg-slate-800 p-4">
        <div className="container mx-auto flex justify-between items-center">
          <Link to="/" className="text-xl font-bold">AI Script Studio</Link>
          <span className="text-slate-400">Dashboard</span>
        </div>
      </nav>
      <main className="container mx-auto px-4 py-8">
        <h2 className="text-2xl font-bold mb-4">我的项目</h2>
        <p className="text-slate-400">功能开发中...</p>
      </main>
    </div>
  )
}

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Login />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  )
}

export default App
