# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮瞄准ham残差簇：非正式俚语、短问句、时间安排、第一人称叙事；以上均加入推广词抑制以避免误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_question_informal_ham` | CoverageSynthesizer | 短问句含u/ur/still且无促销或短号码→ham |
| 新增 | `lf_personal_narrative_firstperson_ham` | CoverageSynthesizer | 第一人称叙事+情绪/关系词且无推广→ham，覆盖长短信 |
| 新增 | `lf_informal_net_polarity_ham` | MicroRepair | 增加长号码及付费短码守卫，避免含口语词的推广短信误判正常 |
| 新增 | `lf_plan_ready_time_ham` | CoverageSynthesizer | 时间词+准备/见面词且无推广→ham，覆盖约定类 |
