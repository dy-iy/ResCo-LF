# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类3条(轻度负面净分/弱化否定结构/淡赞)+正类2条(推荐模式/艺术赞美净分)；PrecisionSurgeon: 三LF删后均掉分，保留；收紧否定、转折和语境守卫，降低误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_artful_balance` | CoverageSynthesizer | 正类：艺术性赞美词净分，转折后加权并做否定过滤 |
| 新增 | `lf_neg_hedged_diminish` | CoverageSynthesizer | 负类：弱化/否定式贬评（not everything works,little more than） |
| 新增 | `lf_neg_tepid_balance` | CoverageSynthesizer | 负类：轻度负面词净分，对转折后文本加权，含否定过滤 |
| 新增 | `lf_pos_recommend_pattern` | CoverageSynthesizer | 正类：显式推荐/值得看/年度最佳类含蓄背书模式 |
| 新增 | `lf_neg_faint_praise` | CoverageSynthesizer | 负类：淡赞贬义（mildly amusing,pleasant but,not very funny） |
