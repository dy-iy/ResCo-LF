# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 全部候选瞄准negative残差：失望与性价比、噪声与房间状况、预订纠纷、员工不专业、结尾判定，多数采用语篇净极性加权；PrecisionSurgeon: 三处：正词典加负向主导守卫与损坏词；推荐LF收紧后置否定与条件；拒绝LF限定作用域

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 补损坏/弱否定词，加正负主导守卫，抑制混合极性误报 |
| 新增 | `lf_neg_lex_noise_sleep_net` | CoverageSynthesizer | negative：以噪声、脏污、硬床、霉味、漏水等房间与睡眠质量词做净极性评分 |
| 新增 | `lf_neg_reservation_admin` | CoverageSynthesizer | negative：预订确认、乱收费、拒绝履约、无记录等管理纠纷结构线索 |
| 新增 | `lf_neg_verdict_tail` | MicroRepair | 提高阈值：弱否定需多条，强否定独立触发，守卫can't recommend正面语境 |
| 新增 | `lf_neg_lex_staff_incompetent_net` | CoverageSynthesizer | negative：瞄准员工不专业、业余、不知情、不帮忙的服务子簇 |
