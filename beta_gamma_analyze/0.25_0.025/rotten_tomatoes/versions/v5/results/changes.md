# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 负类召回落后：补让步转折、冗长/敷衍、反讽弃绝三类负向规则，正类补加权净情感与肯定式褒奖。；PrecisionSurgeon: 收紧三处过宽正负触发：提高正词阈值、加否定/比较/假设守卫、细化否定套话。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexbalance_hedged` | CoverageSynthesizer | 正类加权净情感：结尾与转折后赞誉加权，要求正分明显占优 |
| 新增 | `lf_neg_draggy_or_copout` | CoverageSynthesizer | 负类冗长/敷衍/草率收尾子簇：feels long、not enough、loses steam、copout |
| 新增 | `lf_neg_ironic_dismissal` | CoverageSynthesizer | 负类反讽/让步弃绝：最好的地方是、本可以、不如不看、并不好笑 |
| 新增 | `lf_pos_affirmative_praise` | CoverageSynthesizer | 正类肯定式褒奖：从不拖沓、实打实的工作、值得看推荐、不容错过 |
| 新增 | `lf_neg_lexbalance_v2` | CoverageSynthesizer | 负类加权净情感：转折后与尾句加权，处理轻微、无新意、乏味类权衡式负面 |
