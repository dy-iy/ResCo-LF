# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 残差负类适配/烂片与回避推荐，正类反转尾部及混合好评；3词典+2模式；PrecisionSurgeon: 三LF删除收益均为负，做边界收紧与语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_mediocrity_balance` | CoverageSynthesizer | 负类：平庸/沉闷/浪费等中差评净负分，尾部加权并否定修正 |
| 新增 | `lf_pos_mixed_caveat_balance` | MicroRepair | 收紧尾部强负向拦截，并增加否定短语与正负净胜门槛，减少结尾转折误判。 |
| 新增 | `lf_neg_avoid_recommendation` | CoverageSynthesizer | 负类：劝退/别浪费时间金钱/回避或跳过本片等推荐语 |
| 新增 | `lf_neg_so_bad_funny` | CoverageSynthesizer | 负类：无意搞笑/无法认真对待/最差续集等明确烂片表述 |
