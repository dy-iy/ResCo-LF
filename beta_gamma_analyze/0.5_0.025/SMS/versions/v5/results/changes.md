# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 针对ham残差：口语应和、生活叙事、手机元话语、格言问候；补付费率/幸运抽奖spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_lucky_premium_web` | CoverageSynthesizer | 幸运/免费旅游/付费率短链组合判spam。 |
| 新增 | `lf_ham_life_narrative_balance` | CoverageSynthesizer | 个人关系与日常生活叙事净分，优先ham长文本。 |
| 新增 | `lf_ham_chat_interjection` | CoverageSynthesizer | 覆盖ham口语应和/短聊天，带商业词拦截。 |
