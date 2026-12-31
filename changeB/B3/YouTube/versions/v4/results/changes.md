# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准spam引流、订阅、裸链接残差与ham歌曲短评、极短无推广残差，新增3条spam与2条ham互补候选；PrecisionSurgeon: 收紧视频观点LF：加入推广、引流与互动诱饵通用守卫，并给出删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_video_opinion` | PrecisionSurgeon | delete_delta_q>0，核心覆盖可由其他LF承担。 |
| 新增 | `lf_short_no_promo_ham` | CoverageSynthesizer | 极短无链接无推广线索的感叹或歌词评论，补ham |
| 新增 | `lf_directed_search_promo_spam` | CoverageSynthesizer | check/search+人名或实体引流，补spam人名片子簇 |
