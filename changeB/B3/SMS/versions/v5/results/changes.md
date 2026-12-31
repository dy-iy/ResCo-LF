# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准 ham 残差：极短确认、实体占位、电话困扰、第一人称动态；附一条 URL 引流 spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_url_click_promo_spam` | CoverageSynthesizer | 带 www/.com 与点击免费等推广词，补足 URL 引流 spam |
| 新增 | `lf_first_person_activity_ham` | CoverageSynthesizer | 第一人称进行态叙述且无推广词，覆盖日常动态 ham |
| 新增 | `lf_entity_placeholder_ham` | CoverageSynthesizer | 含 HTML 实体占位符且无推广/长号码，判为 ham |
