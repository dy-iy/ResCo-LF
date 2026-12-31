# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差（期望落差、硬件脏旧、星级价格错配、服务态度），以净极性+结构正则+尾部加权扩覆盖；PrecisionSurgeon: 三条正类LF补通用负面词、否定跳过与强负守卫；前两条附删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_experience_lexbal` | PrecisionSurgeon | 扩充负面词、否定跳过和强负守卫，降低混合负评误报 |
| 新增 | `lf_neg_negated_positive_pattern` | CoverageSynthesizer | 捕捉not/no+正面词的否定表达，弥补词袋极性误判 |
| 新增 | `lf_neg_room_facility_condition_lexbal` | CoverageSynthesizer | 房间设施脏旧破损负向净分，覆盖硬件抱怨子簇 |
| 新增 | `lf_neg_expectation_disappointment_lexbal` | CoverageSynthesizer | 尾部加权失望/不值类净极性，覆盖期望落差残差簇 |
| 新增 | `lf_neg_service_attitude_lexbal` | CoverageSynthesizer | 员工态度与服务失败净极性，覆盖服务抱怨残差簇 |
