# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham残差闲聊/情绪/问候子簇，用笑声、第一人称叙事、亲昵祝福、道歉改期四类互补规则；另加促销密度spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_informal_laughter_ham` | CoverageSynthesizer | 笑声与语气词且无商业词，覆盖闲聊ham |
| 新增 | `lf_promo_density_spam` | CoverageSynthesizer | 多促销词叠加且含链接/长号码，投spam |
| 新增 | `lf_personal_narrative_ham` | CoverageSynthesizer | 第一人称+情绪反思叙述，无推广词投ham |
| 新增 | `lf_apology_plan_ham` | CoverageSynthesizer | 道歉改期+个人时间安排，非商业投ham |
