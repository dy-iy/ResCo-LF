# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准 spam 残差：多线索推广共现、裸 URL、观众呼唤式请求和订阅指令；辅以歌曲回忆 ham。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_multi_promo_cooccurrence` | CoverageSynthesizer | check out、频道和观众词等多线索共现，覆盖分散推广残差 |
| 新增 | `lf_bare_url_spam` | CoverageSynthesizer | 无营销词的裸 URL 或域名即判引流，补足链接残差簇 |
| 新增 | `lf_song_reflection_ham` | CoverageSynthesizer | 歌曲+回忆情感线索且无推广词判 ham，补 0 类残差 |
