# v1 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准World/Business/SciTech残差：朝核地缘、危机人权、商业就业、创始人问答与混合科技词表，模式+词典互补。；PrecisionSurgeon: 三处 LF 都保留，但都收紧边界：体育类 LF 排除商业、营销、政治和科技语境；外交类 LF 排除财经和体育主语。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sports_play` | PrecisionSurgeon | 排除经济/科技/政治语境中的偶然运动词 |
| 新增 | `lf_business_work_lex` | CoverageSynthesizer | Business就业/公司/客户词表，高精词双倍，体育娱乐扣分。 |
| 新增 | `lf_world_crisis_rights_lex` | CoverageSynthesizer | World危机/人权：强词双倍+尾部加权，体育商业扣分。 |
| 新增 | `lf_tech_science_mixed_lex` | CoverageSynthesizer | SciTech：科学/太空/脑与平台科技混合词表，负向商业体育。 |
| 新增 | `lf_world_korea_peninsula_geo` | CoverageSynthesizer | 覆盖World残差中朝核、导弹、军演与政变类强信号短语。 |
