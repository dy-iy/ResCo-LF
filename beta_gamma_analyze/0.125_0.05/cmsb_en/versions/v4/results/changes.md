# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准sexist排斥/刻板/无能子簇与non-sexist引语、平权语篇，优先落后类1；PrecisionSurgeon: 收紧两LF边界：排除个体指涉与侮辱物化词，保留原覆盖

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_disclaimer` | PrecisionSurgeon | 排除指示代词+单数女性及'he is a woman'等个体指涉，保留群体泛化 |
| 修改 | `lf_new_nonsexist_mkr_hashtag` | PrecisionSurgeon | 增补性别侮辱/物化词守卫，避免对含侮辱词的#MKR推文误投非性别歧视 |
| 新增 | `lf_new_sexist_female_preference_rejection` | CoverageSynthesizer | 第一人称排斥/厌恶女性或拒绝女性参与，瞄准sexist偏好拒绝簇 |
| 新增 | `lf_new_sexist_female_incompetence` | CoverageSynthesizer | 女性能力否定/失望/运动贬低，覆盖无能子簇并避开过拟合词 |
| 新增 | `lf_new_nonsexist_like_man_quote` | CoverageSynthesizer | 引语/格言中like a man表达且无贬损，覆盖non-sexist误报 |
