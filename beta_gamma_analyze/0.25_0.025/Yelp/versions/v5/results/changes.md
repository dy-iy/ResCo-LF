# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补漏负面长评终段与摩擦叙事，兼顾正面缓和赞美与店铺属性。；PrecisionSurgeon: 三个高精度LF均保留，重点增加转折、过去时与部分否定守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加入否定/过去时、尾段负面与低星守卫，避免褒转贬误报 |
| 新增 | `lf_pos_mitigated_praise` | MicroRepair | 新增强否定与否定正词守卫，遇失望/不再推荐等直接弃权 |
| 新增 | `lf_neg_never_again_pattern` | CoverageSynthesizer | 负面：不再光顾/永久关门/首次即末次等终态表达 |
| 新增 | `lf_neg_final_lexicon_deep` | CoverageSynthesizer | 负面：末段加权净负极性，覆盖褒贬混合长评终判 |
| 新增 | `lf_neg_friction_sequence` | CoverageSynthesizer | 负面：负面服务语境+等待/询问/经理多重摩擦事件 |
