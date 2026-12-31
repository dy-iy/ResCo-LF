# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 3条负面残差模式+2条正面互补规则；3条问题LF按语境收紧并去误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_negative_concessive_verdict` | JointAgent | 剥离破折插语与题材负面词，not too bad/not worth 分辨，认可式让步不误杀 |
| 新增 | `lf_negative_pace_slog` | JointAgent | 负面：时长/节奏冗长与空洞（minutes、drags、shallow）加权后段判定 |
| 新增 | `lf_negative_absence_deficit` | JointAgent | 负面：否定/匮乏句式（not enough、precious little、fails to）覆盖未召回差评 |
| 新增 | `lf_negative_dismissive_snark` | JointAgent | 负面：劝退/贬损语用（don't bother、wait for video、never laughs）覆盖嘲讽簇 |
| 新增 | `lf_positive_performance_charisma` | JointAgent | 正面：演员魅力/化学反应/节奏感撑片，后段加权并压制负面判词 |
