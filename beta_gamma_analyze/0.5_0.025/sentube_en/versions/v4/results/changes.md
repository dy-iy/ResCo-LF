# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准非垃圾长评论/追问子簇，补对比评价与结构线索；辅以价格码和嵌入域名抓垃圾。；PrecisionSurgeon: 收紧频道自荐与评测正评的垃圾语境守卫，并保留删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | delete_delta_q>0，删除可提分 |
| 修改 | `lf_review_feedback` | PrecisionSurgeon | 屏蔽含赠品/搜链等垃圾语境，避免误投0 |
| 新增 | `lf_embedded_gadget_domain` | CoverageSynthesizer | 垃圾嵌入域名：免费/领取与设备名粘连。 |
| 新增 | `lf_reasoned_long_commentary` | CoverageSynthesizer | 非垃圾长评论：多连接词+个人视角推理。 |
| 新增 | `lf_evaluative_contrast_comment` | CoverageSynthesizer | 非垃圾长评论：正负评价+转折，排除推广。 |
