# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 锁定World与Business低召回残差，用地缘、冲突权利、企业营销、公司结构模式与科技词典互补覆盖。；PrecisionSurgeon: 三LF删分均为负，故保留并做语境守卫收紧：赛事LF排除政治/劳工/科技语境，运动词LF排除商业科技语境，外交LF排除财经税收语境与商业大使用法。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_diplomacy` | PrecisionSurgeon | 遇财政税收经济词或商业大使用法时弃权 |
| 修改 | `lf_sports_play` | PrecisionSurgeon | 运动词若处商业金融或科技太空语境则弃权 |
| 新增 | `lf_world_geopolitics_lex` | CoverageSynthesizer | World：地缘政治/冲突/难民词典净分，排除体育商业科技词干扰。 |
