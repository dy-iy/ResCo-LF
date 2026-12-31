# v2 → v3

本轮决策：新增 LF。JointAgent: 负类残差新增4条+正类1条，并精修正类尾部与两条负类误伤规则

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_room_condition_lexicon` | JointAgent | 覆盖负类客房脏暗破损等物理条件簇，多线索触发 |
| 新增 | `lf_neg_value_disappointment` | JointAgent | 覆盖负类性价比失望与不愿再住，带正尾部守卫 |
| 新增 | `lf_positive_clean_location_comfort` | JointAgent | 补正类地点清洁舒适长尾，负线索严格守卫 |
| 新增 | `lf_neg_star_mismatch` | JointAgent | 覆盖星评名不副实簇，要求否定或负面语境 |
| 新增 | `lf_neg_tail_contrast_balance` | JointAgent | 瞄准负类混合长评，转折后净负情感且负线索占优 |
