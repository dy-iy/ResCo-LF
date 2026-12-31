# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补足负面残差(工艺批评/转折贬评/轻蔑短语)与正面工艺赞美、奏效表达；PrecisionSurgeon: 收紧三LF否定/转折/反讽边界，保留高覆盖正类词典并移除空泛强调词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_craft_praise` | CoverageSynthesizer | 正面:工艺/艺术赞美词簇,瞄准高技艺表达 |
| 新增 | `lf_neg_dismissive_phrase` | CoverageSynthesizer | 负面:轻蔑/劝退短语,覆盖短评残差簇 |
| 新增 | `lf_neg_craft_balance` | CoverageSynthesizer | 负面:工艺类贬义词净分加转折加权,压低配角簇 |
| 新增 | `lf_pos_works_delivers` | CoverageSynthesizer | 正面:影片奏效/兑现承诺的结构化表达 |
| 新增 | `lf_neg_concessive_but` | CoverageSynthesizer | 负面:先扬后抑转折结构,捕捉温和措辞下的否定 |
