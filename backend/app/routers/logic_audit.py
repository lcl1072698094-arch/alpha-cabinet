from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.models.database import get_db
from app.models.schemas import LogicAudit, User
from app.models.pydantic_schemas import LogicAuditCreate, LogicAuditResponse
from app.routers.auth import get_current_user
from app.services.logic_auditor import LogicAuditor

router = APIRouter(prefix="/audit", tags=["逻辑审计"])


@router.post("", response_model=LogicAuditResponse)
async def create_audit(
    data: LogicAuditCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    audit = LogicAudit(user_id=user.id, **data.model_dump())
    db.add(audit)
    await db.commit()
    await db.refresh(audit)

    # 异步触发 AI 首轮审计（不等待结果）
    auditor = LogicAuditor()
    await auditor.first_review(audit, db)
    return audit


@router.get("", response_model=list[LogicAuditResponse])
async def list_audits(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(LogicAudit)
        .where(LogicAudit.user_id == user.id)
        .order_by(desc(LogicAudit.buy_date))
    )
    return result.scalars().all()


@router.get("/{audit_id}", response_model=LogicAuditResponse)
async def get_audit(
    audit_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(LogicAudit).where(LogicAudit.id == audit_id, LogicAudit.user_id == user.id)
    )
    audit = result.scalar_one_or_none()
    if not audit:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="审计记录不存在")
    return audit
