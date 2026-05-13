import datetime
from sqlalchemy import String, Float, Integer, DateTime, Text, Boolean, ForeignKey, JSON, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.database import Base
import enum


class AssetType(str, enum.Enum):
    STOCK = "stock"
    FUTURES = "futures"
    FUND = "fund"
    CRYPTO = "crypto"
    CASH = "cash"
    OTHER = "other"


class TradeDirection(str, enum.Enum):
    LONG = "long"
    SHORT = "short"


class AuditStatus(str, enum.Enum):
    ACTIVE = "active"
    STOPPED = "stopped"
    COMPLETED = "completed"
    VIOLATED = "violated"


# ---------- 用户 ----------
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(256))
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    portfolios = relationship("Portfolio", back_populates="user")
    audit_logs = relationship("LogicAudit", back_populates="user")


# ---------- 资产组合 ----------
class Portfolio(Base):
    __tablename__ = "portfolios"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    name: Mapped[str] = mapped_column(String(100))
    total_value: Mapped[float] = mapped_column(Float, default=0.0)
    cash_balance: Mapped[float] = mapped_column(Float, default=0.0)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    user = relationship("User", back_populates="portfolios")
    holdings = relationship("Holding", back_populates="portfolio")
    snapshots = relationship("PortfolioSnapshot", back_populates="portfolio")


class Holding(Base):
    __tablename__ = "holdings"

    id: Mapped[int] = mapped_column(primary_key=True)
    portfolio_id: Mapped[int] = mapped_column(ForeignKey("portfolios.id"))
    asset_type: Mapped[str] = mapped_column(String(20))
    symbol: Mapped[str] = mapped_column(String(20), index=True)
    name: Mapped[str] = mapped_column(String(100))
    quantity: Mapped[float] = mapped_column(Float)
    cost_price: Mapped[float] = mapped_column(Float)
    current_price: Mapped[float] = mapped_column(Float, default=0.0)
    direction: Mapped[str] = mapped_column(String(10), default="long")

    portfolio = relationship("Portfolio", back_populates="holdings")


class PortfolioSnapshot(Base):
    """资产快照：用于历史净值曲线"""
    __tablename__ = "portfolio_snapshots"

    id: Mapped[int] = mapped_column(primary_key=True)
    portfolio_id: Mapped[int] = mapped_column(ForeignKey("portfolios.id"))
    total_value: Mapped[float] = mapped_column(Float)
    snapshot_date: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    portfolio = relationship("Portfolio", back_populates="snapshots")


# ---------- 交易记录 ----------
class Trade(Base):
    __tablename__ = "trades"

    id: Mapped[int] = mapped_column(primary_key=True)
    portfolio_id: Mapped[int] = mapped_column(ForeignKey("portfolios.id"))
    symbol: Mapped[str] = mapped_column(String(20))
    name: Mapped[str] = mapped_column(String(100))
    asset_type: Mapped[str] = mapped_column(String(20))
    direction: Mapped[str] = mapped_column(String(10))  # buy / sell
    quantity: Mapped[float] = mapped_column(Float)
    price: Mapped[float] = mapped_column(Float)
    amount: Mapped[float] = mapped_column(Float)
    trade_time: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)


# ---------- 买入逻辑 & 逻辑审计 ----------
class LogicAudit(Base):
    """每次买入时记录的买入逻辑，AI 后续跟踪验证"""
    __tablename__ = "logic_audits"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    symbol: Mapped[str] = mapped_column(String(20))
    name: Mapped[str] = mapped_column(String(100))
    buy_price: Mapped[float] = mapped_column(Float)
    buy_date: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    # 用户填写的买入逻辑
    buy_reason: Mapped[str] = mapped_column(Text)
    stop_loss: Mapped[float | None] = mapped_column(Float, nullable=True)
    take_profit: Mapped[float | None] = mapped_column(Float, nullable=True)
    expected_holding_months: Mapped[int | None] = mapped_column(Integer, nullable=True)

    # AI 审计结果
    status: Mapped[str] = mapped_column(String(20), default="active")  # active / stopped / completed / violated
    current_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    max_profit: Mapped[float | None] = mapped_column(Float, nullable=True)
    max_loss: Mapped[float | None] = mapped_column(Float, nullable=True)
    ai_comment: Mapped[str | None] = mapped_column(Text, nullable=True)  # AI 最新评语
    sold_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    sold_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    sold_date: Mapped[datetime.datetime | None] = mapped_column(DateTime, nullable=True)

    # 认知归因
    is_luck: Mapped[bool | None] = mapped_column(Boolean, nullable=True)  # AI 判断是运气还是认知

    user = relationship("User", back_populates="audit_logs")


# ---------- OCR 导入记录 ----------
class OCRRecord(Base):
    __tablename__ = "ocr_records"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    image_path: Mapped[str] = mapped_column(String(500))
    raw_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    json_result: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="pending")  # pending / done / failed
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)


# ---------- 大师智囊团 ----------
class MasterDebate(Base):
    """大师辩论记录"""
    __tablename__ = "master_debates"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    symbol: Mapped[str] = mapped_column(String(20))
    question: Mapped[str] = mapped_column(Text)  # 用户的提问
    debate_result: Mapped[str] = mapped_column(JSON)  # 辩论全文 JSON
    summary: Mapped[str] = mapped_column(Text)  # AI 总结
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)


# ---------- 信息收集 ----------
class WatchSource(Base):
    """关注的 UP 主 / 信息来源"""
    __tablename__ = "watch_sources"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    platform: Mapped[str] = mapped_column(String(50))  # bilibili / weibo / gzh / twitter
    source_id: Mapped[str] = mapped_column(String(200))  # UP主ID / 账号
    source_name: Mapped[str] = mapped_column(String(100))  # 显示名称
    enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)


class MarketAlert(Base):
    """市场机会推送记录"""
    __tablename__ = "market_alerts"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    alert_type: Mapped[str] = mapped_column(String(50))  # sector_rotation / volume_breakout / master_match
    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text)
    symbol: Mapped[str | None] = mapped_column(String(20), nullable=True)
    related_master: Mapped[str | None] = mapped_column(String(50), nullable=True)  # 对应的大师逻辑
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
