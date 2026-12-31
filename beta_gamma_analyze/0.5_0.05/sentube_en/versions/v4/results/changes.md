# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦non-spam残差：产品拥有、对比权衡、假设提问、长文议论、否定解释，均设促销防护规则；PrecisionSurgeon: 频道推广LF误伤正常评论且删除即涨分，建议直接删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 验证误伤严重、删除收益为正，难以用通用守卫修复。 |
| 新增 | `lf_ownership_device_nonspam` | CoverageSynthesizer | 识别第一人称持有设备并排除链接和推广，覆盖拥有类残差子簇 |
| 新增 | `lf_explanatory_negation_reply` | CoverageSynthesizer | 否定+原因解释型回复，覆盖反驳与澄清类非spam评论 |
| 新增 | `lf_hypothetical_ownership_question` | CoverageSynthesizer | 拥有类假设提问，覆盖who has或what if you have短问 |
| 新增 | `lf_comparative_stance_nonspam` | CoverageSynthesizer | 犹豫或对比立场+比较词，覆盖购买权衡长评并排除引流 |
