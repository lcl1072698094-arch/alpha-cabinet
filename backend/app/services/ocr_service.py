"""OCR 识别服务：截图 -> AI 识别 -> 结构化数据"""
import base64
from pathlib import Path


class OCRService:
    """多模态识别服务

    流程：截图 -> 多模态 AI -> JSON 资产报表
    """

    async def recognize(self, image_path: str) -> dict:
        """识别图片，返回结构化资产数据"""
        # TODO: 调用多模态 LLM API
        # 1. 读取图片
        # 2. 调用 LLM Vision API
        # 3. 解析返回的 JSON
        return {
            "holdings": [],
            "total_value": 0.0,
            "cash": 0.0,
        }
