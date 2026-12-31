# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 瞄准ham的ok、个人对话、占位符残差与spam链接促销、短码收费，多范式补召回

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_personal_convo` | CoverageSynthesizer | 无URL长数字推广词且有第一人称/私人对话线索，投ham |
| 新增 | `lf_spam_premium_shortcode` | CoverageSynthesizer | 高费率/PO Box/16+或退订短码发送结构，投spam |
| 新增 | `lf_spam_link_promo` | CoverageSynthesizer | 链接/下载语与免费铃声壁纸游戏等促销CTA共现，投spam |
| 新增 | `lf_ham_placeholder` | CoverageSynthesizer | 含&lt;占位符且无强推广词，多为ham模板闲聊 |
| 新增 | `lf_ok_ack` | CoverageSynthesizer | 整条仅ok/ok lor/okcan等确认语，高精度覆盖ham |
