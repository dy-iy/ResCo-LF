# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖 spam 的 check-out 指令、乞赞长评、纯社交链接，以及 ham 的歌曲年份怀旧和短评子簇；PrecisionSurgeon: lf_video_opinion 因 like 互动诱导误判 ham；提供收紧守卫与删除双候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 新增 sub me、like this comment 等诱导守卫，收紧 like 误触发 |
| 新增 | `lf_short_nonpromo_utterance_ham` | CoverageSynthesizer | 针对 ham 极短评、歌词回声子簇：短句或欢呼且完全无链接、无 check/subscribe 推广线索 |
| 新增 | `lf_checkout_directive_nolink` | CoverageSynthesizer | 瞄准 spam 簇1：没有链接的 check out 我的或请 check out 这种命令式推广 |
| 新增 | `lf_song_age_nostalgia_ham` | CoverageSynthesizer | 针对 ham 簇1：用这首歌X年前、感到老了、时间飞逝、仍在听等怀旧表达 |
| 新增 | `lf_beggar_thumbup_spam` | CoverageSynthesizer | 瞄准 spam 簇0：长评中用跳过评论、我没钱、点个赞、改变人生这套话术乞讨 |
