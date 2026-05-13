"""逻辑审计服务：AI 自动跟踪并验证买入逻辑"""
from sqlalchemy.ext.asyncio import AsyncSession


class LogicAuditor:
    """AI 逻辑审计员

    职责：
    1. 买入时：AI 对用户的买入逻辑给出独立评价
    2. 持仓中：定期检查逻辑是否仍然成立
    3. 卖出时：区分运气 vs 认知，归因分析
    """

    async def first_review(self, audit, db: AsyncSession):
        """买入后的首轮 AI 审计"""
        # TODO: 调用 LLM 分析买入逻辑
        # 暂时跳过，接入 LLM 后实现
        pass

    async def periodic_check(self, db: AsyncSession):
        """定期检查所有活跃的审计项"""
        # TODO: 定期检查逻辑是否仍然成立
        pass

    async def sell_review(self, audit, sold_price: float, sold_reason: str, db: AsyncSession):
        """卖出时的认知归因"""
        # TODO: 调用 LLM 判断是运气还是认知
        pass
