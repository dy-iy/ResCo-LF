# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类补召回：否定褒扬、期待落空、工艺抱怨；正类补层面褒赞与尾部转正；PrecisionSurgeon: 收紧三个正向LF：加负面结论与否定/假设守卫，推荐LF可删

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_tail` | PrecisionSurgeon | 扩展否定跨度并在尾部加负面结论守卫 |
| 新增 | `lf_pos_tail_resolution` | CoverageSynthesizer | 尾部40%净正且剔除否定残留，补混合长评正类 |
| 新增 | `lf_neg_negated_praise` | CoverageSynthesizer | 否定式褒扬与放弃观看短语，瞄准负类中段漏召回 |
| 新增 | `lf_pos_aspect_praise` | CoverageSynthesizer | 表演/剧本等层面正形容词邻近褒赞+尾部净正，补正类 |
| 新增 | `lf_neg_expectation_letdown` | CoverageSynthesizer | 期待落空＋转折混合评，瞄准负类中大量‘本可更好’长评 |
