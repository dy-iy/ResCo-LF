# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam笑声、第一人称条件、参数纠错残差，及spam混淆链接与搜索漏斗，共5条。；PrecisionSurgeon: lf_channel_promotion 精度为0且删除涨分，两个错例中一条确为真实推广却标非垃圾，边界不可修，建议删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 精度0且删除涨分，真实推广错例无法用通用守卫修复，删除 |
| 新增 | `lf_obfuscated_link_spam` | CoverageSynthesizer | 识别(dot)/短链及域名路径混淆链接 |
| 新增 | `lf_laughter_informal_non_spam` | CoverageSynthesizer | 笑声与非正式符号覆盖大量短评，排除推广词 |
| 新增 | `lf_spec_correction_non_spam` | CoverageSynthesizer | 产品参数纠错与否定比较，排除广告词 |
| 新增 | `lf_first_person_conditional_non_spam` | CoverageSynthesizer | 第一人称条件/意愿表达，排除引流后判正常 |
