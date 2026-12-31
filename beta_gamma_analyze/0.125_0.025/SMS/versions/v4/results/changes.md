# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 残差ham三簇与spam链接推广，新增3条ham、2条spam候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_promo_link_winner_spam` | CoverageSynthesizer | 链接/域名叠加中奖或推广词，判spam |
| 新增 | `lf_first_person_state_ham` | CoverageSynthesizer | 第一人称状态/情绪词与无推广，覆盖ham残差私聊 |
| 新增 | `lf_html_entity_chat_ham` | CoverageSynthesizer | lt/gt占位符常见于普通私聊且无促销，判ham |
| 新增 | `lf_wish_calendar_ham` | CoverageSynthesizer | 节日问候与祝愿多线索且无推广，判ham |
| 新增 | `lf_personal_plan_ham` | CoverageSynthesizer | 个人计划/时间词加人称且无推广，补ham计划簇 |
