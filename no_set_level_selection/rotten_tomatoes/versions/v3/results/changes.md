# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准负面残差与正面作品评价，采用结尾结论模式、无能否定短语及加权净极性词典。；PrecisionSurgeon: 收紧正向词否定/让步守卫，praise加子句否定识别，falls_short修双重否定

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_praise` | PrecisionSurgeon | 加子句否定、too/kind of、让步与指代守卫 |
| 新增 | `lf_pos_lexicon_endorsement` | CoverageSynthesizer | 正面：加权净极性词典，含世界/家庭/风格等泛化词。 |
| 新增 | `lf_pos_quality_affirmation` | CoverageSynthesizer | 正面：质量肯定句式与推荐短语，覆盖正面残差。 |
| 新增 | `lf_neg_lexicon_weighted` | CoverageSynthesizer | 负面：加权净极性词典，后段加权，覆盖长评负面。 |
| 新增 | `lf_neg_end_verdict` | CoverageSynthesizer | 负面：结尾否定 verdict/不值得看等模式，覆盖负面残差。 |
