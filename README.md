# AI Script Studio

AI 小说转剧本工具 — 将中文网络小说自动转换为结构化 YAML 剧本。

## 技术栈

- **前端**: React 18 + TypeScript + Vite + TailwindCSS
- **后端**: Python 3.11+ / FastAPI + SQLAlchemy + Celery
- **AI**: Claude API (Anthropic SDK)
- **数据库**: PostgreSQL 16 + Redis 7
- **部署**: Docker Compose

## 快速启动

```bash
# 1. 复制环境变量
cp .env.example .env
# 编辑 .env，填入你的 ANTHROPIC_API_KEY

# 2. 启动所有服务
docker compose up -d

# 3. 访问
# 前端:    http://localhost:3000
# 后端 API: http://localhost:8000
# API 文档: http://localhost:8000/docs
# Flower:  http://localhost:5555
```

## 本地开发（不用 Docker）

### 后端

```bash
cd backend
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```

### 前端

```bash
cd frontend
npm install
npm run dev
```

## 环境变量

| 变量 | 必填 | 说明 |
|------|------|------|
| `ANTHROPIC_API_KEY` | ✅ | Claude API 密钥 |
| `DATABASE_URL` | ✅ | PostgreSQL 连接串 |
| `REDIS_URL` | ✅ | Redis 连接串 |
| `SECRET_KEY` | ✅ | JWT 签名密钥 |
| `CORS_ORIGINS` | ❌ | CORS 允许来源 |
| `DEFAULT_AI_MODEL` | ❌ | AI 模型，默认 claude-sonnet-4-20250514 |

## 项目结构

```
├── frontend/          # React SPA
├── backend/           # FastAPI 后端
├── docker-compose.yml # 服务编排
├── .env.example       # 环境变量模板
└── CLAUDE.md          # Claude Code 开发指南
```
