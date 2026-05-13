import os
import json
import uuid
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.database import get_db
from app.models.schemas import OCRRecord, Portfolio, Holding, User
from app.models.pydantic_schemas import OCRUploadResponse
from app.routers.auth import get_current_user
from app.config import settings

router = APIRouter(prefix="/ocr", tags=["截图导入"])


@router.post("/upload", response_model=OCRUploadResponse)
async def upload_screenshot(
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """上传持仓截图，AI 自动识别并导入"""
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="请上传图片文件")

    # 保存图片
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    ext = file.filename.split(".")[-1] if "." in file.filename else "png"
    filename = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(settings.UPLOAD_DIR, filename)

    content = await file.read()
    with open(filepath, "wb") as f:
        f.write(content)

    record = OCRRecord(
        user_id=user.id,
        image_path=filepath,
        status="pending",
    )
    db.add(record)
    await db.commit()
    await db.refresh(record)

    # TODO: 异步调用多模态 AI 识别
    # 暂时返回 pending 状态，前端可轮询结果
    return OCRUploadResponse(
        id=record.id,
        status="pending",
        message="图片已上传，AI 识别中...",
    )


@router.get("/records")
async def list_records(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(OCRRecord)
        .where(OCRRecord.user_id == user.id)
        .order_by(OCRRecord.created_at.desc())
        .limit(50)
    )
    return result.scalars().all()
