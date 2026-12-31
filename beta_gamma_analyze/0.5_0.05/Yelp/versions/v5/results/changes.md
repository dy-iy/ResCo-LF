# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面电话服务、期待落空、尾部否决与数字摩擦，兼补正面价值推荐；多用 lexicon_balance。；PrecisionSurgeon: 修复暖词LF否定/退场守卫，服务LF加负面语境拦截并给出删除候选，负向多线索LF去除误触发词并加正向覆盖与习语清洗。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_warm_lexicon_balance` | PrecisionSurgeon | 加否定前置与强负面退场守卫，清理习语并提高正负比阈值。 |
| 新增 | `lf_neg_call_wait_lexbalance` | CoverageSynthesizer | 覆盖负面电话/等待服务簇，尾部加权净负极性 |
| 新增 | `lf_neg_expectation_gap_balance` | CoverageSynthesizer | 覆盖先扬后抑/期待落空簇，尾部负向加权 |
| 新增 | `lf_pos_value_recommend_balance` | CoverageSynthesizer | 补正面价值/推荐/氛围簇，尾部加权净正极性 |
| 新增 | `lf_neg_wait_or_charge_pattern` | CoverageSynthesizer | 数字+等待/收费摩擦结构，覆盖服务等待与隐性收费 |
