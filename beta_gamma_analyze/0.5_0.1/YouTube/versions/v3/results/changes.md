# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补漏：spam 的 check 引流、裸链接、悲情求赞；ham 的年份怀旧、超短非推广评论；PrecisionSurgeon: 收紧lf_video_opinion：补交互引流与全大写刷屏守卫，减少误放行；覆盖有价值不删。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 补 sub me、赞评互动等通用引流守卫与全大写刷屏降级弃权，保留覆盖不删。 |
| 新增 | `lf_short_neutral_comment_ham` | CoverageSynthesizer | 超短无推广评论（含重复吟唱/艺人名）判ham |
| 新增 | `lf_checkout_spam` | CoverageSynthesizer | check out/check+渠道链接类引流spam |
| 新增 | `lf_years_nostalgia_ham` | CoverageSynthesizer | 覆盖歌曲发布多年怀旧类ham，排除推广线索 |
| 新增 | `lf_link_only_promo_spam` | CoverageSynthesizer | 裸URL或URL+关注/推广词且无内容评价的spam |
