# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面残差：长文本中庸/失望叙事、预约取消与等待摩擦；辅以正向混合后总结式背书；PrecisionSurgeon: 三项LF均保留并收紧边界：修复宽泛否定触发、反事实褒扬与低星终判、混合正负误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_final_affirm_lexicon` | PrecisionSurgeon | 增加低星、反事实/条件褒扬与未消解失望守卫，防末段误判。 |
| 新增 | `lf_pos_overall_endorse_balance` | MicroRepair | 加入否定词前窗、扩展负面短语与低星守卫，要求无尾段负面且负面计数受限。 |
| 新增 | `lf_neg_long_narrative_balance` | CoverageSynthesizer | 长文本负面净极性，末35%与转折后加权，覆盖中庸失望 |
| 新增 | `lf_neg_service_wait_friction` | CoverageSynthesizer | 负面服务/等待摩擦簇：无人招呼、上错单、态度差净计数 |
| 新增 | `lf_neg_cancel_appointment_pattern` | CoverageSynthesizer | 负面预约/Groupon取消、临时爽约与不诚信商户表述 |
