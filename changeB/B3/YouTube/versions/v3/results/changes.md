# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补足垃圾推广的裸链接、求助刷赞与长文引流子簇，并新增长时间怀旧与情感分享类正常评论规则。；PrecisionSurgeon: 收紧视频评价LF的订阅/点赞引导守卫，并提供删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_long_audience_pitch_spam` | CoverageSynthesizer | 长文、密集大写或数字、面向观众号召且无歌曲评价的推广 |
| 新增 | `lf_emotion_share_ham` | CoverageSynthesizer | 情感分享、致歉外语、共鸣式短评判正常，无推广词 |
| 新增 | `lf_nostalgia_time_ham` | CoverageSynthesizer | 谈多年前、怀旧、初听的短评判为正常，排除推广线索 |
