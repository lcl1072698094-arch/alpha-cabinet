"""Pydantic schemas for API request/response validation"""
import datetime
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


# ====== 用户认证 ======
class UserCreate(BaseModel):
    username: str = Field(..., min_length=2, max_length=50)
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserInfo(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True


# ====== 资产组合 ======
class PortfolioCreate(BaseModel):
    name: str
    total_value: float = 0.0
    cash_balance: float = 0.0


class HoldingCreate(BaseModel):
    asset_type: str
    symbol: str
    name: str
    quantity: float
    cost_price: float
    current_price: float = 0.0
    direction: str = "long"


class HoldingResponse(HoldingCreate):
    id: int
    portfolio_id: int

    class Config:
        from_attributes = True


class PortfolioResponse(BaseModel):
    id: int
    name: str
    total_value: float
    cash_balance: float
    holdings: list[HoldingResponse] = []

    class Config:
        from_attributes = True


# ====== 交易记录 ======
class TradeCreate(BaseModel):
    symbol: str
    name: str
    asset_type: str
    direction: str  # buy / sell
    quantity: float
    price: float
    note: Optional[str] = None


class TradeResponse(TradeCreate):
    id: int
    amount: float
    trade_time: datetime.datetime

    class Config:
        from_attributes = True


# ====== 逻辑审计 ======
class LogicAuditCreate(BaseModel):
    symbol: str
    name: str
    buy_price: float
    buy_reason: str
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    expected_holding_months: Optional[int] = None


class LogicAuditResponse(BaseModel):
    id: int
    symbol: str
    name: str
    buy_price: float
    buy_date: datetime.datetime
    buy_reason: str
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    status: str
    current_price: Optional[float] = None
    max_profit: Optional[float] = None
    max_loss: Optional[float] = None
    ai_comment: Optional[str] = None
    is_luck: Optional[bool] = None

    class Config:
        from_attributes = True


# ====== OCR 导入 ======
class OCRUploadResponse(BaseModel):
    id: int
    status: str
    message: str


# ====== 大师智囊团 ======
class DebateQuestion(BaseModel):
    symbol: str
    question: str


class DebateResponse(BaseModel):
    id: int
    symbol: str
    question: str
    debate_result: dict
    summary: str
    created_at: datetime.datetime


# ====== 信息收集 ======
class WatchSourceCreate(BaseModel):
    platform: str
    source_id: str
    source_name: str


class WatchSourceResponse(WatchSourceCreate):
    id: int
    enabled: bool

    class Config:
        from_attributes = True


class MarketAlertResponse(BaseModel):
    id: int
    alert_type: str
    title: str
    content: str
    symbol: Optional[str] = None
    related_master: Optional[str] = None
    is_read: bool
    created_at: datetime.datetime

    class Config:
        from_attributes = True
