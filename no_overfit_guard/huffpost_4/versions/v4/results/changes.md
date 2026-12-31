# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准Business职业/消费、World国际政要、Sci/Tech科研太空、Sports球星视频，用词典+模式扩覆盖。；PrecisionSurgeon: 收紧数字科技边界，为体育事件与项目加跨领域守卫，均保留不删

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_athlete_highlight` | CoverageSynthesizer | 补Sports球星/集锦视频子簇，用赛事词+球星名判召回。 |
| 新增 | `lf_world_country_governance` | CoverageSynthesizer | 补World国际政要/冲突子簇，用国名+治理或伤亡词判定。 |
| 新增 | `lf_scitech_science_discovery` | CoverageSynthesizer | 补Sci/Tech科研发现与太空地球子簇，避开过拟合词。 |
| 新增 | `lf_business_consumer_retail` | CoverageSynthesizer | 补Business消费零售/出行服务子簇，用消费者词+商业主体锚点。 |
| 新增 | `lf_business_workplace_advice` | CoverageSynthesizer | 补Business职业建议/职场技能子簇，用职场词+商业锚点提高精度。 |
