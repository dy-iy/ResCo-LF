# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对negative低召回，新增4条语篇净极性+1条健康安全模式，覆盖清洁、噪音、服务、性价比。；PrecisionSurgeon: 收紧三LF边界：否定转折加权、反语推荐豁免、孤立抱怨弃权

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_avoid_or_reject` | PrecisionSurgeon | 反语式“推荐不够/极力推荐”属褒扬，予弃权 |
| 新增 | `lf_neg_health_safety_pattern` | CoverageSynthesizer | 瞄准negative；食物中毒、虫害、失窃、安全隐患等强负向事件模式。 |
| 新增 | `lf_neg_cleanliness_hazard_lex` | CoverageSynthesizer | 瞄准negative；清洁卫生、异味、虫害等负向词净分，尾部加权。 |
