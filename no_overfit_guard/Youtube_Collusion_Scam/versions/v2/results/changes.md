# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 优先补0类低召回：反诈警告串、市场/监管辩论净分、内容批判无引流；1类补苦情见证+求助与专家吹捧。；PrecisionSurgeon: 低覆盖风险讨论LF误放行协同求助，建议删除或加求助守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_expert_praise_profit_echo` | CoverageSynthesizer | 1类：多发言者吹捧专家/经纪并同时报盈利数字，无警告 |
| 新增 | `lf_anti_scam_warning_thread` | CoverageSynthesizer | 0类：频道式反诈警告且其他发言无背书/盈利诉求 |
| 新增 | `lf_lifechange_story_help_seeker` | CoverageSynthesizer | 1类：苦情/翻身见证发言+他人讨教助手，跨作者呼应 |
| 新增 | `lf_market_regulation_debate_balance` | CoverageSynthesizer | 0类：技术/监管/估值辩论净分高且无任何引流邀约 |
| 新增 | `lf_creator_critique_no_solicitation` | CoverageSynthesizer | 0类：集中批评标题/缩略图/带节奏且全程无引流与盈利宣称 |
