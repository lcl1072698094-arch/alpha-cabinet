"""大师智囊团：多智能体红蓝对垒"""

# 大师角色配置
MASTER_PROFILES = {
    "巴菲特": {
        "style": "价值投资",
        "focus": "护城河、安全边际、长期持有、现金流折现",
        "personality": "稳健、耐心、长期主义",
    },
    "索罗斯": {
        "style": "反身性理论",
        "focus": "市场情绪、趋势拐点、宏观博弈、盛衰周期",
        "personality": "激进、敏锐、逆向思维",
    },
    "查理·芒格": {
        "style": "多元思维模型",
        "focus": "心理偏误、跨学科思维、能力圈、逆向思考",
        "personality": "理性、博学、直击本质",
    },
    "利弗莫尔": {
        "style": "趋势交易",
        "focus": "关键点位、趋势确认、仓位管理、止损纪律",
        "personality": "纪律性、耐心等待、果断出击",
    },
}


class MasterMindCouncil:
    """大师智囊团议会

    对同一投资问题，多位大师分别发表观点，然后综合总结。
    """

    async def debate(self, symbol: str, question: str) -> dict:
        """发起大师辩论

        当前为模拟实现，后续接入 LLM 后：
        1. 为每位大师构建角色 prompt
        2. 并行调用 LLM，让各大师从自身风格出发回答问题
        3. 总结共识与分歧
        """
        opinions = {}
        for name, profile in MASTER_PROFILES.items():
            opinions[name] = {
                "position": "待 LLM 接入后生成",
                "reasoning": f"基于{profile['style']}方法论的分析",
                "key_points": [
                    f"从{profile['focus']}角度分析",
                ],
            }

        summary = (
            f"## 辩论总结\n\n"
            f"关于 {symbol} 的 {question}，各大师观点如下：\n\n"
            f"**共识点：** 待 LLM 接入后分析\n"
            f"**分歧点：** 待 LLM 接入后分析\n"
            f"**综合建议：** 待 LLM 接入后生成\n"
        )

        return {
            "debate": {
                "symbol": symbol,
                "question": question,
                "masters": opinions,
            },
            "summary": summary,
        }
