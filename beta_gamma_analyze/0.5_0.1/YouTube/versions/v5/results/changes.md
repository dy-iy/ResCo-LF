# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补spam残差：裸订阅请求、点赞诱导、长篇乞求、全角混淆链接；加一条ham情感赞美；PrecisionSurgeon: 补自我推广与互动诱饵守卫，收紧怀旧触发，保留该LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_years_nostalgia_ham` | PrecisionSurgeon | 加自我推广/点赞诱饵否定守卫，避免把引流和互动诱饵当怀旧 |
| 新增 | `lf_subscribe_request_any` | CoverageSynthesizer | 无链接的裸订阅请求、订阅互换与感叹号号召，排除已订阅自述 |
| 新增 | `lf_thumb_bait_spam` | CoverageSynthesizer | thumbs up if…、把本条顶上去、求赞等互动诱饵，需含thumb词 |
| 新增 | `lf_obfuscated_url_fullwidth` | CoverageSynthesizer | 全角字符、字符间加空格或hxxp/(dot)等混淆链接形态 |
| 新增 | `lf_attraction_praise_ham` | CoverageSynthesizer | 短评论对外貌/魅力的个人赞美，排除推广与链接词 |
