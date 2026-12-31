# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam询问、中性纠正、玩笑闲聊及spam引流话术，模式与结构互补。；PrecisionSurgeon: 收紧频道推广触发，需明确CTA并避开引用式语境；为好评类恢复加赠品/链接屏蔽；对低精度LF提供删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_review_feedback` | PrecisionSurgeon | 好评若伴随赠品/引流链接则弃权，屏蔽夹带广告 |
| 新增 | `lf_offsite_testimonial_spam` | CoverageSynthesizer | 覆盖spam中站外搜索/站点+亲历成功见证的推广结构。 |
| 新增 | `lf_casual_humor_chatter` | CoverageSynthesizer | 覆盖non-spam中lol/玩笑/表情等轻松闲聊，排除引流词。 |
| 新增 | `lf_domain_obfuscated_gift_spam` | CoverageSynthesizer | 覆盖spam中用(dot)混淆域名、分享链接及礼品卡安装话术。 |
| 新增 | `lf_conversational_question` | CoverageSynthesizer | 覆盖non-spam向作者/观众发问的普通疑问句，排除搜索引流。 |
