# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: ham召回落后，瞄准个人情感、日常自述、约定确认、关怀问候与情绪发泄五类残差子簇，采用模式与词典净分。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_emotion_affection_balance_ham` | CoverageSynthesizer | 情感/亲密词≥2且无推广/链接/短码，投ham，覆盖簇2情感子簇 |
| 新增 | `lf_profanity_venting_ham` | CoverageSynthesizer | 粗口/泄愤词且无推广/短码，投ham，区分垃圾营销 |
| 新增 | `lf_plan_confirm_ham` | CoverageSynthesizer | 确认词+计划/地点/时间词且无链接短码，投ham，补足约定确认 |
| 新增 | `lf_relational_care_phrase_ham` | CoverageSynthesizer | 关系关怀短语（想念/晚安/保重等）且无推广，投ham，覆盖情感问候 |
| 新增 | `lf_mundane_self_action_ham` | CoverageSynthesizer | 第一人称日常自述（i'm gonna/on my way等）且无推广，投ham，覆盖簇0 |
