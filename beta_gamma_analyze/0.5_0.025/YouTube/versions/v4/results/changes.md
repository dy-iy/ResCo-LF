# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖spam搜索引流、裸链接、订阅催粉、watch分享与多线索密度；辅以歌曲情感ham

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_subscribe_solicit_spam` | CoverageSynthesizer | subscrib/suscrib加催粉线索，排除已订阅陈述 |
| 新增 | `lf_song_emotion_comment_ham` | CoverageSynthesizer | 含歌曲或音乐且带情感回忆表达、无引流线索则判ham |
| 新增 | `lf_search_directive_spam` | CoverageSynthesizer | 命令式搜索他人名字或频道，典型站外引流 |
