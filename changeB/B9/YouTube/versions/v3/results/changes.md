# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻spam的checkout、求助与社交链接引流残差，并补ham怀旧时间与粉丝称呼簇。；PrecisionSurgeon: 收紧lf_video_opinion推广与互动诱导边界，并提供删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_video_opinion` | PrecisionSurgeon | 删除后留一验证涨分且误伤需复杂守卫，直接删除 |
| 新增 | `lf_checkout_imperative_spam` | CoverageSynthesizer | 覆盖check out/看我内容/带链接的祈使引流残差。 |
| 新增 | `lf_nostalgia_time_ham` | CoverageSynthesizer | 覆盖提及歌曲/视频发布年限的怀旧式正常评论。 |
| 新增 | `lf_fan_address_ham` | CoverageSynthesizer | 覆盖短评论中粉丝示爱/直接称呼艺人的ham簇。 |
| 新增 | `lf_plea_begging_spam` | CoverageSynthesizer | 覆盖长文求助/点赞订阅乞求式spam残差。 |
