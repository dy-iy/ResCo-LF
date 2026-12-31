# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补强spam引流/互推/点赞乞求与ham短感叹、歌曲年份回忆残差；PrecisionSurgeon: 收紧视频评价LF：排除求订阅与点赞诱导话术，保留真实评价。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 增加sub me与点赞诱导的通用排除守卫 |
| 新增 | `lf_short_fan_casual_ham` | CoverageSynthesizer | 短感叹、重复词、非正式吐槽或单词粉评，排除推广 |
| 新增 | `lf_comment_upvote_plea_spam` | CoverageSynthesizer | 明确索要点赞/顶评论/投票，识别互动乞求型推广 |
