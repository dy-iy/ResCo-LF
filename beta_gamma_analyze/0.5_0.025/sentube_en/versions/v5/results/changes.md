# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 主攻非垃圾残差：歌曲时间点问答、短肯定回复、设备性价比对比、第一人称使用体验、音乐短赞。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_affirmative_reply_short` | CoverageSynthesizer | 以yes/no/that's开头的简短回应讨论，排除链接与推广。 |
| 新增 | `lf_device_comparison_value` | CoverageSynthesizer | 设备或车辆参数与价格对比评论，无链接与促销码。 |
| 新增 | `lf_song_timestamp_curiosity` | CoverageSynthesizer | 识别含时间戳/询问曲名的音乐类正常评论，排除引流。 |
| 新增 | `lf_music_praise_short` | CoverageSynthesizer | 音乐/音频词叠加正面评价词的短评，排除广告。 |
| 新增 | `lf_first_person_experience_review` | CoverageSynthesizer | 第一人称持有/使用经历加评价与理由的正常长评论。 |
