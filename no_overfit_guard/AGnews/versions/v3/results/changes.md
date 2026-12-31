# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 重点补商业零售与公司交易子簇，兼补World国际线报、体育比分结构、科技电信平台线索；PrecisionSurgeon: 三例均保留并收紧：技术计算加商业语境守卫，体育LF改用词边界匹配，科学LF排除卫星广播商业语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_score_game` | CoverageSynthesizer | 比分数字+赛事动词结构识别体育战报 |
| 新增 | `lf_world_intl_report` | CoverageSynthesizer | 瞄准World国际冲突与官方线报大子簇 |
| 新增 | `lf_biz_corp_deal` | CoverageSynthesizer | 瞄准公司出售/并购/高管变动商业新闻 |
| 新增 | `lf_tech_telecom_platform` | CoverageSynthesizer | 瞄准电信/芯片/操作系统平台类科技新闻 |
| 新增 | `lf_biz_retail_holiday` | CoverageSynthesizer | 瞄准商业零售/假日购物子簇 |
