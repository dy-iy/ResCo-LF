# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补全性别角色规训、女性偏好贬低、引言格言与#ADayWithoutWomen积极表述缺口，模式与结构规则互补覆盖class1/0。；PrecisionSurgeon: 收紧真人秀闲聊LF：加入女性贬损词、厨房/性化指令与外貌嘲讽守卫，防误判为0

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_new_nonsexist_reality_tv_banter` | PrecisionSurgeon | 加入女性贬损词与厨房/性化命令守卫，避免把节目语境下的性别歧视判为0 |
| 新增 | `lf_new_sexist_female_aversion_refusal` | CoverageSynthesizer | 识别拒绝/不喜女性参与领域及female X贬低，补class1偏好排斥子簇。 |
| 新增 | `lf_new_sexist_role_policing_v2` | CoverageSynthesizer | 识别男女行为规训、men only排他及too X for a girl，覆盖class1角色规训子簇。 |
| 新增 | `lf_new_sexist_essentialist_role` | CoverageSynthesizer | 识别if you're female...should、本质主义角色与情绪贬低，补class1剩余。 |
