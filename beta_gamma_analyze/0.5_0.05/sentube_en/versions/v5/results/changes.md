# v3 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准non-spam残差：泛产品/车辆锚词、短问句、纯YouTube链接，配强促销护栏。；PrecisionSurgeon: 收紧频道推广边界：排除辩解、转述、自指语境，并要求明确对外推广邀约；同时给出删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_channel_promotion` | PrecisionSurgeon | delete_delta_q>0 且覆盖极低，误伤画面/对话类评论。 |
| 新增 | `lf_product_anchor_nonpromo` | CoverageSynthesizer | 泛指产品/车辆锚词覆盖abstain主体，强护栏防spam误伤 |
