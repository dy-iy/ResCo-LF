# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对非诈骗三大残差簇与诈骗邮件/付费拉人簇，新增3条非诈骗结构化与词典规则、2条诈骗模式规则。；PrecisionSurgeon: 对三个误报型 LF 做边界收紧：加入跨样本诈骗信号校验与正规JD否定语境，避免泛化词误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_spare_time_income` | PrecisionSurgeon | 排除佣金/薪资型正规销售语境，收紧收入承诺词 |
| 新增 | `lf_scam_paid_gig_lex` | CoverageSynthesizer | 付费拉人/零成本/佣金网赚净分，覆盖scam招募簇 |
| 新增 | `lf_scam_cv_email_deadline` | CoverageSynthesizer | 结合截止日期、邮件投CV与全大写列表识别经典招聘诈骗 |
| 新增 | `lf_non_scam_formal_employer` | CoverageSynthesizer | EEO/福利/背景调查等正式雇主标记，互补覆盖长文本 |
