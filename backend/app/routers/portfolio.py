from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.database import get_db
from app.models.schemas import Portfolio, Holding, Trade, PortfolioSnapshot
from app.models.pydantic_schemas import (
    PortfolioCreate, PortfolioResponse, HoldingCreate, HoldingResponse,
    TradeCreate, TradeResponse,
)
from app.routers.auth import get_current_user
from app.models.schemas import User

router = APIRouter(prefix="/portfolio", tags=["资产组合"])


@router.post("", response_model=PortfolioResponse)
async def create_portfolio(
    data: PortfolioCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    portfolio = Portfolio(user_id=user.id, **data.model_dump())
    db.add(portfolio)
    await db.commit()
    await db.refresh(portfolio)
    return portfolio


@router.get("", response_model=list[PortfolioResponse])
async def list_portfolios(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Portfolio).where(Portfolio.user_id == user.id)
    )
    portfolios = result.scalars().all()
    # 加载 holdings
    for p in portfolios:
        r = await db.execute(select(Holding).where(Holding.portfolio_id == p.id))
        p.holdings = r.scalars().all()
    return portfolios


@router.get("/{portfolio_id}", response_model=PortfolioResponse)
async def get_portfolio(
    portfolio_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Portfolio).where(Portfolio.id == portfolio_id, Portfolio.user_id == user.id)
    )
    portfolio = result.scalar_one_or_none()
    if not portfolio:
        raise HTTPException(status_code=404, detail="组合不存在")
    r = await db.execute(select(Holding).where(Holding.portfolio_id == portfolio.id))
    portfolio.holdings = r.scalars().all()
    return portfolio


@router.post("/{portfolio_id}/holdings", response_model=HoldingResponse)
async def add_holding(
    portfolio_id: int,
    data: HoldingCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Portfolio).where(Portfolio.id == portfolio_id, Portfolio.user_id == user.id)
    )
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="组合不存在")
    holding = Holding(portfolio_id=portfolio_id, **data.model_dump())
    db.add(holding)
    await db.commit()
    await db.refresh(holding)
    return holding


@router.post("/{portfolio_id}/trades", response_model=TradeResponse)
async def add_trade(
    portfolio_id: int,
    data: TradeCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Portfolio).where(Portfolio.id == portfolio_id, Portfolio.user_id == user.id)
    )
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="组合不存在")
    trade = Trade(
        portfolio_id=portfolio_id,
        amount=data.quantity * data.price,
        **data.model_dump(),
    )
    db.add(trade)
    await db.commit()
    await db.refresh(trade)
    return trade


@router.get("/{portfolio_id}/trades", response_model=list[TradeResponse])
async def list_trades(
    portfolio_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Trade).where(Trade.portfolio_id == portfolio_id)
    )
    return result.scalars().all()
