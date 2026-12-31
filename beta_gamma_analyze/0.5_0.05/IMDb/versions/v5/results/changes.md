# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准改编失望、不值/后悔、通篇贬损三类负向残差，以及长文整体赞许与个人推荐两类正向残差；主用0.6~0.7尾段加权的lexicon_balance，辅以正则模式，避免与既有LF重叠。；PrecisionSurgeon: 保留三个高覆盖LF，重点加否定、转折和结论尾段守卫，收紧误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_quality_balance` | PrecisionSurgeon | 正词计数受否定和结尾负评干扰，加否定过滤与尾段校验。 |
| 新增 | `lf_neg_dismissive_tone_balance` | CoverageSynthesizer | 负向：强烈贬损+多重缺点线索累积，尾段出现失望/浪费补分 |
| 新增 | `lf_pos_endorsement_balance` | CoverageSynthesizer | 正向：长文整体赞许词（喜欢/推荐/好看）净优势，末尾段加倍 |
| 新增 | `lf_pos_personal_rating_pattern` | CoverageSynthesizer | 正向：明确个人推荐/评分/喜爱短语模式，排除负面词共存 |
| 新增 | `lf_neg_regret_value_balance` | CoverageSynthesizer | 负向：不值/退款/后悔类后悔语与尾段加权，压过正向价值词 |
