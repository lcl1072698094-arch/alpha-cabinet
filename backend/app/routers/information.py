from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.models.database import get_db
from app.models.schemas import WatchSource, MarketAlert, User
from app.models.pydantic_schemas import WatchSourceCreate, WatchSourceResponse, MarketAlertResponse
from app.routers.auth import get_current_user

router = APIRouter(prefix="/information", tags=["信息收集"])


# ====== 关注源管理 ======
@router.post("/watch", response_model=WatchSourceResponse)
async def add_watch_source(
    data: WatchSourceCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    source = WatchSource(user_id=user.id, **data.model_dump())
    db.add(source)
    await db.commit()
    await db.refresh(source)
    return source


@router.get("/watch", response_model=list[WatchSourceResponse])
async def list_watch_sources(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(WatchSource).where(WatchSource.user_id == user.id)
    )
    return result.scalars().all()


@router.delete("/watch/{source_id}")
async def delete_watch_source(
    source_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(WatchSource).where(WatchSource.id == source_id, WatchSource.user_id == user.id)
    )
    source = result.scalar_one_or_none()
    if not source:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="关注源不存在")
    await db.delete(source)
    await db.commit()
    return {"message": "已删除"}


# ====== 行情数据 ======
@router.get("/market/quote/{symbol}")
async def get_quote(symbol: str):
    """获取实时行情（A股/期货）"""
    from app.services.market_service import MarketService
    service = MarketService()
    data = await service.get_quote(symbol.upper())
    return data


@router.get("/market/sector-flow")
async def get_sector_flow():
    """获取板块资金流向"""
    from app.services.market_service import MarketService
    service = MarketService()
    data = await service.get_sector_flow()
    return data


@router.get("/market/futures")
async def get_futures():
    """获取期货主力合约行情"""
    from app.services.market_service import MarketService
    service = MarketService()
    data = await service.get_futures()
    return data


# ====== 市场提醒 ======
@router.get("/alerts", response_model=list[MarketAlertResponse])
async def list_alerts(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(MarketAlert)
        .where(MarketAlert.user_id == user.id)
        .order_by(desc(MarketAlert.created_at))
        .limit(50)
    )
    return result.scalars().all()


@router.post("/alerts/{alert_id}/read")
async def mark_alert_read(
    alert_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(MarketAlert).where(MarketAlert.id == alert_id, MarketAlert.user_id == user.id)
    )
    alert = result.scalar_one_or_none()
    if not alert:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="提醒不存在")
    alert.is_read = True
    await db.commit()
    return {"message": "已标记为已读"}
