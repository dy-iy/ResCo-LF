# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 主攻负面残差：全篇净极性、等待投诉线索与结尾裁决；辅以正面门店极性。；PrecisionSurgeon: 三条正面LF删除均掉分，故统一改为收紧边界：否定窗扩大、后置负面/低星/过去式守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_lex_pos_overall` | CoverageSynthesizer | 正面全篇净极性，后段加权与推荐短语 |
| 新增 | `lf_lex_neg_overall` | CoverageSynthesizer | 负面全篇净极性，转折后段加权，覆盖长文本 |
| 新增 | `lf_lex_neg_service_wait` | CoverageSynthesizer | 负面服务等待与未兑现线索，源自泛化信号卡 |
| 新增 | `lf_final_verdict_negative` | CoverageSynthesizer | 结尾否决短语裁决，优先负面总结段 |
| 新增 | `lf_lex_pos_staff_clean` | CoverageSynthesizer | 正面员工与门店净极性，覆盖短评簇 |
