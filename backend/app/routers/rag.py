from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.models.database import get_db
from app.models.schemas import MasterDebate, User
from app.models.pydantic_schemas import DebateQuestion, DebateResponse
from app.routers.auth import get_current_user
from app.agents.master_minds import MasterMindCouncil

router = APIRouter(prefix="/rag", tags=["大师智囊团"])


@router.post("/debate", response_model=DebateResponse)
async def debate(
    data: DebateQuestion,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """发起大师辩论：多位大师对同一问题发表观点"""
    council = MasterMindCouncil()
    result = await council.debate(data.symbol, data.question)

    record = MasterDebate(
        user_id=user.id,
        symbol=data.symbol,
        question=data.question,
        debate_result=result["debate"],
        summary=result["summary"],
    )
    db.add(record)
    await db.commit()
    await db.refresh(record)
    return DebateResponse(
        id=record.id,
        symbol=record.symbol,
        question=record.question,
        debate_result=record.debate_result,
        summary=record.summary,
        created_at=record.created_at,
    )


@router.get("/history", response_model=list[DebateResponse])
async def debate_history(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(MasterDebate)
        .where(MasterDebate.user_id == user.id)
        .order_by(desc(MasterDebate.created_at))
        .limit(50)
    )
    return result.scalars().all()
