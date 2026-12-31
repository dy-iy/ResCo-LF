# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 三成瞄准负面残差（失望叙事/优惠摩擦/比较贬低），两成瞄准正面混合与双重否定褒奖；PrecisionSurgeon: 三处均为高价值LF，保留并加通用边界守卫，避免误伤正评。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_tail_glow` | PrecisionSurgeon | 结尾增加离店、否定和换店守卫，抑制长评结尾褒义误判。 |
| 修改 | `lf_neg_final_verdict_lex` | PrecisionSurgeon | 清洗不会失望等否定式褒义及skip the line误触发。 |
| 新增 | `lf_neg_comparison_diminish_lex` | CoverageSynthesizer | 负面簇0与未覆盖簇0：比较贬低、味道平庸、不值价 |
| 新增 | `lf_neg_coupon_friction_lex` | CoverageSynthesizer | 负面簇1：团购券、缺货、被推诿等交易摩擦信号 |
| 新增 | `lf_pos_unqualified_praise_pattern` | CoverageSynthesizer | 正面簇0/1：无保留褒奖与双重否定式肯定，附负面守卫 |
