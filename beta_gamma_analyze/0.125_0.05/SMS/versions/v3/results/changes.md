# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：占位符、闲聊粒子、第一人称、know请求、问候语，严控垃圾词门槛

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_casual_lex_ham` | CoverageSynthesizer | 语篇净分：闲聊词≥2且无垃圾词，补大残差簇 |
| 新增 | `lf_ph_placeholder_ham` | CoverageSynthesizer | 含&lt;#&gt;占位符且无推广词，补ham占位簇 |
| 新增 | `lf_warm_greeting_ham` | CoverageSynthesizer | 温暖问候且无推广/号码，补good morning簇 |
| 新增 | `lf_first_person_no_promo_ham` | CoverageSynthesizer | 第一人称+生活事件且无链接短码，补闲聊簇 |
| 新增 | `lf_know_particle_ham` | CoverageSynthesizer | know/let know+pls/da，补知识交互ham簇 |
