# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮主攻负面残差：警示拒绝、餐饮健康、噪音房间及混合尾段，多线索词典与语用结构。；PrecisionSurgeon: 收紧正面词典否定守卫、修复推荐双重否定与本服务故障消解误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 加入否定短语与负面词惩罚，抑制负面文本误触发 |
| 修改 | `lf_neg_service_failure` | PrecisionSurgeon | 故障已修复/补偿时弃权，并补充正面词护栏 |
| 新增 | `lf_neg_food_health_lexicon` | CoverageSynthesizer | 餐饮健康负面词群，覆盖生病与食物差评。 |
| 新增 | `lf_neg_core_lexicon_weighted` | CoverageSynthesizer | 负面词典+转折/尾段加权，覆盖混合长评负面。 |
| 新增 | `lf_neg_noise_comfort_lexicon` | CoverageSynthesizer | 噪音睡眠与房间不适双线索，补客房负面。 |
