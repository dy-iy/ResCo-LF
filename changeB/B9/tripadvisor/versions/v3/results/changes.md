# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负面残差三簇，以净极性、价值落差、服务态度、房间状况与结论段否决五条互补候选。；PrecisionSurgeon: 收紧员工/推荐触发并加全局负面守卫；词典改词边界与否定计数；高删益LF附删除候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_helpful_staff` | PrecisionSurgeon | 增加全局负面守卫，避免混合负评因员工赞语误报 |
| 删除 | `lf_positive_recommend_or_return` | PrecisionSurgeon | delete_delta_q为正，删除可立即提分 |
| 修改 | `lf_pos_lexicon_net` | PrecisionSurgeon | 改词边界计数并处理否定/前缀，增加强负面守卫 |
| 新增 | `lf_neg_service_attitude` | CoverageSynthesizer | 服务态度负面净分，覆盖粗鲁、拒绝、无帮助 |
| 新增 | `lf_neg_value_mismatch` | CoverageSynthesizer | 价格/星级落差短语，覆盖不值与低星抱怨 |
| 新增 | `lf_neg_room_condition_net` | CoverageSynthesizer | 房间清洁与设施缺陷净分，覆盖脏旧狭小 |
| 新增 | `lf_neg_lex_net_contrast` | CoverageSynthesizer | 长文本净极性，后半段加权，覆盖混合评价负面 |
| 新增 | `lf_neg_conclusion_verdict` | CoverageSynthesizer | 结论段否决短语+全文负面线索，覆盖末尾转向 |
