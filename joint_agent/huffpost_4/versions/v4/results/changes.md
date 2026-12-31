# v3 → v4

本轮决策：新增 LF。JointAgent: 优先补Sci/Tech与World残差，新增5条互补规则；对3条问题LF加语境守卫收紧边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_scitech_platform_privacy` | JointAgent | 覆盖科技平台、隐私与数字产品语境，避开体育/商业误触。 |
| 新增 | `lf_world_public_affairs` | JointAgent | 覆盖国际公共事务与海外灾难，抑制体育/商业/科技误触。 |
| 新增 | `lf_scitech_research_history` | JointAgent | 覆盖科研发现、古代与历史探索类文本，排除灾难新闻。 |
| 新增 | `lf_business_work_career` | JointAgent | 覆盖职场、职业建议与消费经营类商业文本。 |
| 新增 | `lf_sports_athlete_media` | JointAgent | 覆盖体育媒体、运动员与赛事语境，排除政治商业科技。 |
