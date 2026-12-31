# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 优先补World缺口：国外事件+国际机构双语料；商务/科技用净分词典；体育补阵容交易。；PrecisionSurgeon: 三LF均保留（删则掉分），各加通用语境守卫：科技防体育/商业误伤，体育防政治国际误伤，商业防科技/世界误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sports_events` | PrecisionSurgeon | 奥运/世界杯需无军政灾难语境；职业联盟加劳资治理守卫 |
| 新增 | `lf_world_foreign_incident` | CoverageSynthesizer | 境外国家/城市名+伤亡暴恐词，判国际突发新闻指World |
| 新增 | `lf_world_intl_institutions` | CoverageSynthesizer | 联合国/首脑/条约等国际机构词，判全球外交指World |
| 新增 | `lf_tech_science_lexicon` | CoverageSynthesizer | 科研/太空/数码强词加权并扣减体育与金融词，判Sci/Tech |
| 新增 | `lf_sports_roster_moves` | CoverageSynthesizer | 教练/球员/伤病/交易与联盟赛事词共现，补Sports召回 |
