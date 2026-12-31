# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准负面残差（老化设施、预订纠纷、服务失败），3词典+2否定结构；PrecisionSurgeon: 两处正向短语LF补整体负面语境与目标排除守卫，并给出删除候选；高价值词典LF补拼写容错并小幅提高含负面词时的得分门槛

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_booking_dispute` | CoverageSynthesizer | 预订扣费纠纷共现，瞄准残差簇2 |
