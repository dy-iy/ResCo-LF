# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准Business/Sports残差大簇，新增能源公司、企业资金模式、赛事竞争与战报、科技媒体五条互补LF。；PrecisionSurgeon: 三条LF删除均降分，改为收紧边界的modify修复

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_competition_lexicon` | CoverageSynthesizer | Sports强赛事词配弱比赛词，覆盖联赛/杯赛/教练等残差簇。 |
| 新增 | `lf_business_energy_company_lexicon` | CoverageSynthesizer | Business能源/公司/财务词组合，需强线索+弱线索达阈值。 |
| 新增 | `lf_scitech_science_media_lexicon` | CoverageSynthesizer | Sci/Tech科学、太空、数字媒体强词配网络/服务弱词，覆盖科技残差。 |
| 新增 | `lf_sports_match_report_pattern` | CoverageSynthesizer | 通讯社/体育网电头+多体育词+比赛动作，跨赛事覆盖Sports战报。 |
| 新增 | `lf_business_corporate_money_pattern` | CoverageSynthesizer | 企业主体+商业动作+金额/百分比，精准覆盖Business公司新闻。 |
