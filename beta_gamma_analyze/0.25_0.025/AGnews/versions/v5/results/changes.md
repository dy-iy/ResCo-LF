# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对商业法律与零售统计、科技自然与数字媒体、世界外交冲突残差，采用高精度词表+金额/标记结构互补；PrecisionSurgeon: 三类LF均保留并收紧边界：为科技/游戏网络LF加商业财经守卫，为体育战报LF加市场数字与灾难语境守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_technology_computing` | PrecisionSurgeon | 科技词落入财报/股价/订单语境时弃权，避免把商业新闻判成科技 |
| 新增 | `lf_world_diplomacy_conflict` | CoverageSynthesizer | 世界外交冲突：政府、外交、军事与伤亡高精词并排除体育 |
| 新增 | `lf_scitech_nature_signals` | CoverageSynthesizer | 科技自然残差：太空、地质、生命科学高精词 |
| 新增 | `lf_scitech_media_telecom` | CoverageSynthesizer | 科技数字媒体：在线/音视频/电信与服务平台共现，含HTML强标记 |
| 新增 | `lf_business_legal_distress` | CoverageSynthesizer | 商业残差：公司破产诉讼监管与财务词共现 |
