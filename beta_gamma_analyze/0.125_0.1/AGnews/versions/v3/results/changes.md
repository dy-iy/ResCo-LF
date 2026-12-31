# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 本轮3条瞄准Business（零售/财务困境/并购），1条Sports得分战报，1条Sci/Tech消费电子。；PrecisionSurgeon: 公司行为LF收紧金融语境；科技LF加商业守卫；科学LF去掉泛词单独触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_scoring_recap` | CoverageSynthesizer | 覆盖Sports得分战报残留子簇，识别得分数据与关键比赛短语。 |
| 新增 | `lf_scitech_consumer_electronics` | CoverageSynthesizer | 瞄准Sci/Tech消费电子与游戏设备子簇，设备词加科技语境。 |
| 新增 | `lf_business_retail_holiday` | CoverageSynthesizer | 瞄准Business零售与假日购物子簇，结合零售词与销售/市场指标。 |
| 新增 | `lf_business_corporate_distress` | CoverageSynthesizer | 覆盖Business破产/债务/股价异动残留子簇，需财务困境词加公司市场词。 |
| 新增 | `lf_business_deals_ma` | CoverageSynthesizer | 瞄准Business并购出售子簇，排除纯科技产品收购以降低跨界冲突。 |
