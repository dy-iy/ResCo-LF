# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖1类：职业贬低、群体负面断言、择偶/能力偏好；0类：like-a-man习语、谴责性别歧视。；PrecisionSurgeon: 扩充冒犯词/性别词干避免无性别词LF误判0；免责转折LF仅保留复数组别概括

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_no_gender_terms` | MicroRepair | 补齐women、mens等复数形态，收紧性别词漏判边界 |
| 新增 | `lf_new_nonsexist_idiom_simile` | CoverageSynthesizer | 0类：like a man、think like a man等成语式比喻并非贬损；排除'像女孩'式侮辱 |
| 新增 | `lf_new_nonsexist_condemn_sexism` | CoverageSynthesizer | 0类：指责他人、推文或评论为性别歧视，包括我们举报；排除 I'm not sexist 免责声明 |
| 新增 | `lf_new_sexist_profession_dismissal` | CoverageSynthesizer | 1类：女性从业者被否定、拒绝认真对待，由否定动词和职业词共同作用 |
| 新增 | `lf_new_sexist_gender_preference_claim` | CoverageSynthesizer | 1类：招聘、选拔时偏好男性，或认为男性优于女性，或用群体能力贬低；对应 hire 例 |
