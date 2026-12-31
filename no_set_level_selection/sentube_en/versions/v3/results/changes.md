# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准非垃圾残余愿望、直接提问、比较权衡及折扣码、搜索式软广垃圾。；PrecisionSurgeon: 删除低精度频道推广与评测反馈LF，后者加链接/赠品守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | precision 0、覆盖极小，误伤反问与正常分享 |
| 修改 | `lf_review_feedback` | PrecisionSurgeon | 含链接/赠品广告语时弃权，避免给spam投0 |
| 新增 | `lf_promo_code_price_spam` | CoverageSynthesizer | 折扣码、限时价与价格清单结构，判垃圾 |
| 新增 | `lf_comparison_deliberation_non_spam` | CoverageSynthesizer | 比较/权衡后缀主观措辞，覆盖产品讨论判非垃圾 |
| 新增 | `lf_wish_ownership_non_spam` | CoverageSynthesizer | 覆盖未覆盖簇1的愿望/持有表达，排链接促销后判非垃圾 |
