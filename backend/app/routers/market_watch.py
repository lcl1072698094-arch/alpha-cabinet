from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.database import get_db

router = APIRouter(prefix="/market-watch", tags=["智能机会捕手"])


@router.get("/opportunities")
async def get_opportunities():
    """获取符合大师逻辑的潜在机会"""
    from app.services.market_service import MarketService
    service = MarketService()
    opportunities = await service.scan_opportunities()
    return {"opportunities": opportunities}


@router.post("/scan")
async def trigger_scan():
    """手动触发全市场扫描"""
    from app.services.market_service import MarketService
    service = MarketService()
    result = await service.full_scan()
    return {"message": "扫描完成", "result": result}
