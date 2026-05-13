"""
Alpha-Cabinet 演示服务器
无需数据库，直接运行即可看到所有API效果
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uvicorn
import os
import asyncio
from openai import AsyncOpenAI

app = FastAPI(title="Alpha-Cabinet 演示版", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

# ====== 数据模型 ======
class LoginReq(BaseModel): username: str; password: str
class RegisterReq(BaseModel): username: str; password: str
class AuditReq(BaseModel): symbol: str; name: str; buy_price: float; buy_reason: str; stop_loss: Optional[float] = None; take_profit: Optional[float] = None
class DebateReq(BaseModel): idea: str  # 用户的投资想法，不再是 symbol + question
class WatchSourceReq(BaseModel): platform: str; source_id: str; source_name: str
class PortfolioReq(BaseModel): name: str; total_value: float = 0; cash_balance: float = 0

# ====== 根 ======
@app.get("/")
async def root():
    return {"name": "Alpha-Cabinet 演示版", "version": "0.1.0", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/demo", response_class=HTMLResponse)
async def demo():
    html_path = os.path.join(os.path.dirname(__file__), "demo_ui.html")
    with open(html_path, "r", encoding="utf-8") as f:
        return f.read()

# ====== 认证 ======
fake_users = {}
fake_token = "demo-token-123"

@app.post("/auth/register")
async def register(data: RegisterReq):
    if data.username in fake_users:
        raise HTTPException(400, "用户已存在")
    fake_users[data.username] = data.password
    return {"access_token": fake_token, "token_type": "bearer"}

@app.post("/auth/login")
async def login(data: LoginReq):
    if data.username not in fake_users:
        raise HTTPException(401, "用户名或密码错误")
    return {"access_token": fake_token, "token_type": "bearer"}

@app.get("/auth/me")
async def me():
    return {"id": 1, "username": "demo_user"}

# ====== 资产组合 ======
fake_portfolios = [
    {"id": 1, "name": "我的组合", "total_value": 1000000, "cash_balance": 200000,
     "holdings": [
         {"id": 1, "symbol": "600519", "name": "贵州茅台", "quantity": 100, "cost_price": 1800, "current_price": 1880, "asset_type": "stock", "direction": "long"},
         {"id": 2, "symbol": "000858", "name": "五粮液", "quantity": 500, "cost_price": 145, "current_price": 152, "asset_type": "stock", "direction": "long"},
         {"id": 3, "symbol": "AU", "name": "沪金", "quantity": 10, "cost_price": 580, "current_price": 598, "asset_type": "futures", "direction": "long"},
     ]}
]

@app.get("/portfolio")
async def list_portfolios():
    return fake_portfolios

@app.post("/portfolio")
async def create_portfolio(data: PortfolioReq):
    return {"id": 2, **data.model_dump(), "holdings": []}

# ====== 逻辑审计 ======
fake_audits = [
    {"id": 1, "symbol": "600519", "name": "贵州茅台", "buy_price": 1800, "buy_date": "2026-01-15T10:30:00",
     "buy_reason": "茅台提价 + 消费复苏，估值处于历史低位，安全边际充足", "stop_loss": 1600, "take_profit": 2200,
     "status": "active", "current_price": 1880, "max_profit": 5.2, "max_loss": -2.1,
     "ai_comment": "逻辑合理：提价+复苏的逻辑正在被验证，建议继续持有观察"},
    {"id": 2, "symbol": "000858", "name": "五粮液", "buy_price": 145, "buy_date": "2026-02-20T14:00:00",
     "buy_reason": "跟随茅台提价，次高端放量", "stop_loss": 130,
     "status": "active", "current_price": 152, "max_profit": 6.8, "max_loss": -1.5,
     "ai_comment": "跟随策略有效，但需关注次高端竞争格局"},
]

@app.get("/audit")
async def list_audits():
    return fake_audits

@app.post("/audit")
async def create_audit(data: AuditReq):
    return {"id": 3, **data.model_dump(), "buy_date": datetime.now().isoformat(),
            "status": "active", "current_price": data.buy_price, "max_profit": 0, "max_loss": 0,
            "ai_comment": "AI正在分析你的买入逻辑..."}

# ====== 大师智囊团（真实 AI 驱动）======
MASTER_PROFILES = {
    "巴菲特": {
        "style": "价值投资",
        "system": "你是沃伦·巴菲特，世界上最著名的价值投资者。你的投资哲学：寻找有深厚护城河的企业，以合理价格买入优质公司，长期持有。你注重：现金流、ROE、管理层质量、品牌护城河。你说话风格：朴实、直白、用简单的话讲深刻的道理。你经常用比喻和生活化的例子。回答控制在150字以内，先说你的立场（看好/谨慎/不看好），再给理由，最后给一句建议。",
    },
    "索罗斯": {
        "style": "反身性理论",
        "system": "你是乔治·索罗斯，反身性理论创始人，宏观对冲大师。你的投资哲学：市场价格总是扭曲基本面，这种扭曲反过来影响基本面（反身性）。你注重：市场情绪、趋势拐点、宏观博弈、盛衰周期。你说话风格：犀利、洞察力强、喜欢指出别人思维的盲点。回答控制在150字以内，先说你的立场，再指出对方逻辑的漏洞，最后给建议。",
    },
    "芒格": {
        "style": "多元思维模型",
        "system": "你是查理·芒格，巴菲特的合伙人，以博学和多元思维模型闻名。你的投资哲学：用多个学科的核心模型来理解世界和投资，避免认知偏误。你注重：心理偏误、跨学科思维、能力圈、逆向思考。你说话风格：幽默、一针见血、喜欢用典故和逆向思维。回答控制在150字以内，先说立场，再从跨学科角度分析，最后给建议。",
    },
    "利弗莫尔": {
        "style": "趋势交易",
        "system": "你是杰西·利弗莫尔，史上最伟大的趋势交易者。你的投资哲学：市场永远是对的，不要和趋势作对。赚钱靠的不是猜对方向，而是做对的时候重仓、错的时候轻仓。你注重：关键点位、趋势确认、仓位管理、止损纪律。你说话风格：直接、纪律性强、强调执行。回答控制在150字以内，先说立场，再从趋势角度分析，最后给具体的交易建议。",
    },
}

# 使用环境变量中的 API 配置
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "sk-e88dbc841ada40c29dcccf661c9ff35a")
DEEPSEEK_BASE_URL = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
DEEPSEEK_MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")

client = AsyncOpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)

async def ask_master(master_name: str, profile: dict, user_idea: str) -> dict:
    """调用 DeepSeek 让某位大师分析用户的投资想法"""
    try:
        response = await client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=[
                {"role": "system", "content": profile["system"]},
                {"role": "user", "content": f"一个投资者向你请教，他的想法是：\n\n{user_idea}\n\n请从你的投资风格出发，分析他的想法，给出你的观点和建议。"}
            ],
            max_tokens=300,
            temperature=0.8,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        reply = f"（AI暂时无法回复：{str(e)[:50]}）"

    return {
        "name": master_name,
        "style": profile["style"],
        "content": reply,
    }

async def generate_summary(ideas: list[dict], user_idea: str) -> str:
    """让 AI 总结各位大师的观点"""
    try:
        debate_text = "\n\n".join([f"{i['name']}（{i['style']}）：\n{i['content']}" for i in ideas])
        response = await client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=[
                {"role": "system", "content": "你是一个投资辩论主持人。请总结各位投资大师对一个投资者想法的观点，提炼共识点和分歧点，并给出综合建议。语言简洁有力。控制在150字以内。"},
                {"role": "user", "content": f"投资者的想法：{user_idea}\n\n各位大师的观点：\n{debate_text}\n\n请总结共识、分歧和综合建议。"}
            ],
            max_tokens=300,
            temperature=0.5,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"（总结生成失败）"


@app.post("/rag/debate")
async def debate(data: DebateReq):
    """真实 AI 驱动的大师辩论"""
    # 并行调用 4 位大师
    tasks = [ask_master(name, profile, data.idea) for name, profile in MASTER_PROFILES.items()]
    opinions = await asyncio.gather(*tasks)

    # 生成总结
    summary = await generate_summary(opinions, data.idea)

    return {
        "id": 1,
        "idea": data.idea,
        "debate_result": {"masters": opinions},
        "summary": summary,
        "created_at": datetime.now().isoformat(),
    }

@app.get("/rag/history")
async def debate_history():
    return []

# ====== 截图导入 ======
@app.post("/ocr/upload")
async def ocr_upload():
    return {"id": 1, "status": "pending", "message": "图片已上传，AI识别中..."}

@app.get("/ocr/records")
async def ocr_records():
    return []

# ====== 信息收集 ======
fake_sources = [
    {"id": 1, "platform": "bilibili", "source_id": "UC123", "source_name": "交易员小明", "enabled": True},
    {"id": 2, "platform": "gzh", "source_id": "investABC", "source_name": "ABC投资笔记", "enabled": True},
]

@app.get("/information/watch")
async def list_sources():
    return fake_sources

@app.post("/information/watch")
async def add_source(data: WatchSourceReq):
    return {"id": 3, **data.model_dump(), "enabled": True}

@app.get("/information/market/quote/{symbol}")
async def get_quote(symbol: str):
    mock_data = {
        "600519": {"symbol": "600519", "name": "贵州茅台", "price": 1880.50, "change_pct": 1.25},
        "000858": {"symbol": "000858", "name": "五粮液", "price": 152.30, "change_pct": 0.85},
        "AU": {"symbol": "AU", "name": "沪金主力", "price": 598.20, "change_pct": -0.30},
        "CU": {"symbol": "CU", "name": "沪铜主力", "price": 72500, "change_pct": 0.65},
    }
    return mock_data.get(symbol.upper(), {"symbol": symbol, "name": "未知", "price": 0, "change_pct": 0})

@app.get("/information/market/sector-flow")
async def sector_flow():
    return [
        {"sector": "半导体", "net_inflow": 45.2, "change_pct": 2.35},
        {"sector": "人工智能", "net_inflow": 38.7, "change_pct": 3.12},
        {"sector": "新能源", "net_inflow": -12.3, "change_pct": -0.85},
        {"sector": "白酒", "net_inflow": 28.6, "change_pct": 1.56},
    ]

@app.get("/information/market/futures")
async def futures():
    return [
        {"symbol": "AU", "name": "沪金", "price": 598.20, "change_pct": -0.30},
        {"symbol": "CU", "name": "沪铜", "price": 72500, "change_pct": 0.65},
        {"symbol": "RB", "name": "螺纹钢", "price": 3650, "change_pct": -1.20},
        {"symbol": "SC", "name": "原油", "price": 528, "change_pct": 0.45},
    ]

@app.get("/information/alerts")
async def alerts():
    return []

# ====== 智能机会捕手 ======
@app.get("/market-watch/opportunities")
async def opportunities():
    return {"opportunities": [
        {"type": "sector_rotation", "title": "半导体板块资金大幅流入", "content": "半导体板块今日净流入45.2亿，涨幅2.35%，符合巴菲特关注行业龙头逻辑", "symbol": "688981", "related_master": "巴菲特"},
        {"type": "volume_breakout", "title": "沪金突破前高", "content": "沪金主力突破600关口，趋势确认，符合利弗莫尔关键点位策略", "symbol": "AU", "related_master": "利弗莫尔"},
    ]}

@app.post("/market-watch/scan")
async def trigger_scan():
    return {"message": "扫描完成", "result": {"sectors": [], "futures": [], "alerts_generated": 2}}

# ====== 启动 ======
if __name__ == "__main__":
    print("=" * 50)
    print("  Alpha-Cabinet 演示服务器")
    print("=" * 50)
    print(f"  API 文档: http://127.0.0.1:8000/docs")
    print(f"  健康检查: http://127.0.0.1:8000/health")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8000)
