# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 互补覆盖正负残差：净极性加权、强誉模式、喜剧贬评、虚拟遗憾结构；PrecisionSurgeon: 收紧三类LF语境守卫，抑制转折、比较、惯用搭配与条件式误伤，保留核心触发词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_critical_praise` | PrecisionSurgeon | 加否定/假设前缀与后文未否定负面评价守卫，拦截先扬后抑 |
| 修改 | `lf_positive_audience_appeal` | PrecisionSurgeon | 补比较、否定、反身前缀及后文负面评价守卫，避免反讽误判正面 |
| 修改 | `lf_negative_critical_pan` | PrecisionSurgeon | awful/terrible须为谓语式或修饰评价名词，排除 awful lot、事件类名词 |
| 新增 | `lf_pos_lexicon_balance` | CoverageSynthesizer | 正向净极性+转折后加权，覆盖长评好评 |
| 新增 | `lf_neg_lexicon_balance` | CoverageSynthesizer | 负向净极性+转折后加权，覆盖广泛差评 |
| 新增 | `lf_pos_acclaim_pattern` | CoverageSynthesizer | 强誉评短语模式，覆盖肯定型好评 |
| 新增 | `lf_neg_comedy_weak` | CoverageSynthesizer | 喜剧/笑料贬评模式，瞄准弱喜剧子簇 |
