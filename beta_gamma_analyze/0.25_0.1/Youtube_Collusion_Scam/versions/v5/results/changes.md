# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻class 0残差：行情闲聊、社区互动、价格预测类无引流判0，另补导师见证引流判1；PrecisionSurgeon: 两条LF均为误判型（把诈骗串判0），收紧市场闲聊与粉丝串的无推广守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_structural_fan_thread_no_promo` | PrecisionSurgeon | 用共享推广/收益金额/导师/联系方式模式替代窄关键词表，收紧无推广判定 |
| 新增 | `lf_structural_qa_support_no_enticement` | CoverageSynthesizer | class0：多人问答互相鼓励、无联系方式或收益承诺 |
| 新增 | `lf_lexicon_mentorship_gain_pitch` | CoverageSynthesizer | class1：多人围绕导师/托管获利见证并引流联络，判1 |
| 新增 | `lf_lexicon_market_correction_chat` | CoverageSynthesizer | class0：多发言人行情/DCA闲聊且无任何引流见证，判0 |
| 新增 | `lf_pattern_price_target_chatter` | CoverageSynthesizer | class0：多级价位预测/底部争论，无引流与收益见证 |
