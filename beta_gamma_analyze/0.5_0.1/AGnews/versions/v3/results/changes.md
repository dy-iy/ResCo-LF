# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主攻商业零售/破产与体育赛果/教练，辅以消费电子科技；采用词汇平衡与成绩正则。；PrecisionSurgeon: 收紧公司行动、计算与科学三类的边界，排除金融/政治语境误触

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_team_result` | CoverageSynthesizer | 瞄准体育球队与教练子簇，体育词净胜商业干扰词。 |
| 新增 | `lf_tech_consumer_electronics` | CoverageSynthesizer | 瞄准科技消费电子与游戏设备子簇，产品词双命中。 |
| 新增 | `lf_biz_retail_shopping` | CoverageSynthesizer | 瞄准商业零售与节日消费子簇，零售词加商业指标双命中。 |
| 新增 | `lf_sports_score_pattern` | CoverageSynthesizer | 瞄准体育赛果子簇，比分与得分正则跨赛事泛化。 |
| 新增 | `lf_biz_bankruptcy_distress` | CoverageSynthesizer | 瞄准商业破产/重组/债务子簇，困境词加公司语境。 |
