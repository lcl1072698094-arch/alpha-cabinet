# Alpha-Cabinet（阿尔法内阁）

基于大模型驱动的私有化投资风控与决策审计系统。

## 项目结构

```
touzi/
├── backend/              # Python FastAPI 后端
│   ├── app/
│   │   ├── main.py              # 入口
│   │   ├── config.py            # 配置
│   │   ├── models/              # 数据库模型
│   │   ├── routers/             # API 路由
│   │   ├── services/            # 业务逻辑
│   │   └── agents/              # AI 多智能体
│   ├── Dockerfile               # Docker 部署
│   └── requirements.txt
├── mobile/               # Flutter 移动端 APP
│   └── lib/
│       ├── main.dart            # 入口
│       ├── config/              # 配置
│       ├── services/            # API 服务
│       └── pages/               # 页面
├── docker-compose.yml    # 一键部署
└── tools/                # Flutter SDK
```

## 快速启动

### 1. 后端（本地开发）

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 2. 后端（Docker 部署到云服务器）

```bash
# 在云服务器上
docker compose up -d
```

### 3. 移动端

```bash
cd mobile
flutter pub get
flutter run
```

## 五大功能模块

| 模块 | 说明 |
|---|---|
| 大师智囊团 (RAG) | 巴菲特、索罗斯等大师方法论辩论 |
| 截图导入 (OCR) | 手机截图 → AI 自动识别持仓 |
| 逻辑审计 | 记录买入逻辑，AI 跟踪验证 |
| 智能机会捕手 | 板块监控 + 大师逻辑匹配推送 |
| 信息收集 | A股/期货行情 + UP主动态 |
