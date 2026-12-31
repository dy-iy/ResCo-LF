# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准诈骗类多角色错拼与空泛承诺，并用具体职责结构补齐正常类残差。；PrecisionSurgeon: 收紧公司套话与文职模糊LF，要求诈骗信号；删除居家赚钱LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_spare_time_income` | PrecisionSurgeon | delete_delta为正且误伤真实招聘，直接删除 |
| 新增 | `lf_lex_scam_promise_vs_concrete` | CoverageSynthesizer | 诈骗：高密度通用职位与福利承诺，缺少具体资历技术词 |
| 新增 | `lf_struct_concrete_duties_nonscam` | CoverageSynthesizer | 正常：地点汇报关系加具体操作职责，且无诈骗承诺 |
