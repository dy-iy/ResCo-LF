# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 主攻negative残差，兼顾positive：转折/尾段加权净极性+去向/俗套/力荐模式；PrecisionSurgeon: 收紧正典否定/转折守卫并扩充负词；audience 加弱化与转折过滤；neg v2 扩正词保精度

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_residual_lexicon_v2` | CoverageSynthesizer | positive残差长评：褒义净极性，转折与尾段加权判正 |
| 新增 | `lf_neg_residual_lexicon_v3` | CoverageSynthesizer | negative残差长评：贬义净极性，转折与尾段加权判负 |
| 新增 | `lf_pos_endorsement_pattern` | CoverageSynthesizer | positive模式：不拖沓/值得看/难忘等明确力荐句式 |
| 新增 | `lf_neg_predictable_cliche` | CoverageSynthesizer | negative模式：俗套/可预测/似曾相识等套路化贬评 |
| 新增 | `lf_neg_goes_nowhere_pattern` | CoverageSynthesizer | negative模式：无进展/拖沓/过长/失效等显式差评短语 |
