# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补spam：裸链引流、恳求式拉票、长文乞求；补ham：歌龄怀旧、无推广短反应。；PrecisionSurgeon: 补充 sub me 与 like this comment 守卫，防止推广误判为评价。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 加入 sub me 等交换词及 like this comment 互动诱导，避免误判推广。 |
| 新增 | `lf_short_nonpromo_reaction_ham` | CoverageSynthesizer | 超短无推广词的反应、呼应或重复短语判为正常 |
| 新增 | `lf_comment_plea_spam` | CoverageSynthesizer | 请赞评论、求助被听见、无钱推广等恳求式自我推销 |
| 新增 | `lf_nostalgia_timeframe_ham` | CoverageSynthesizer | 歌龄/回望时间表述，排除推广词后判正常怀旧评论 |
| 新增 | `lf_bare_short_link_spam` | CoverageSynthesizer | 链接且正文极少评价词：覆盖裸链接与短促链接推广 |
