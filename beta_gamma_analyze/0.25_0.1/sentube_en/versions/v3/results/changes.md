# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补足非垃圾短评与问询类，新增搜索引流及混淆链接垃圾规则。；PrecisionSurgeon: 删除低价值误伤频道推广；评价反馈加垃圾引流守卫，另给删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | 覆盖极低且两例误伤，删除收益为正，直接移除 |
| 新增 | `lf_short_colloquial_banter` | CoverageSynthesizer | 覆盖短小口语闲聊，用长度与垃圾线索排除广告。 |
| 新增 | `lf_obfuscated_link_reward` | CoverageSynthesizer | 覆盖用dot或异常短域名混淆链接的奖励类垃圾。 |
| 新增 | `lf_search_bait_money_pitch` | CoverageSynthesizer | 覆盖引导搜索、炫收益或听说的垃圾引流话术。 |
| 新增 | `lf_curious_challenge_question` | CoverageSynthesizer | 覆盖对视频内容好奇或质疑的非垃圾问句。 |
