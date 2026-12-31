# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准 Business 职场/贸易政策残差、World 外国政要与冲突、Sci/Tech 自然科研发现，采用模式+词典组合约束。；PrecisionSurgeon: 收紧体育赛事、数字科技、外交三类 LF 的触发条件，加入商业、劳工、体育、数字语境校验，外交 LF 需满足核心外事条件。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_world_foreign_geography` | CoverageSynthesizer | 覆盖World国际事务残差：多外国地名共现且排除商业金融上下文。 |
| 新增 | `lf_biz_workplace_career` | CoverageSynthesizer | 覆盖Business职场/管理/职业建议残差簇，多线索才投票并排除体育科技。 |
| 新增 | `lf_scitech_nature_research` | CoverageSynthesizer | 覆盖Sci/Tech自然生物研究与奇特发现残差，科研词配物种词。 |
| 新增 | `lf_biz_trade_policy` | CoverageSynthesizer | 覆盖Business贸易关税、财政税收与宏观政策残差，双线索确保精度。 |
| 新增 | `lf_world_leader_attack` | CoverageSynthesizer | 覆盖World政要遇袭/政变/武装冲突簇，政要词+暴力词双约束。 |
