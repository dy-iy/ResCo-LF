# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 997 | 119 |
| LF 覆盖 | 2627 → 2934 | 303 → 339 |
| LF 新增 / 丢失覆盖 | 307 / 0 | 36 / 0 |
| 聚合输出 | 2627 → 2934 | 303 → 339 |
| 新增 / 丢失输出 | 307 / 0 | 36 / 0 |
| 预测变化样本 | 310 | 36 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 30 | 3 → 3 |
| 概率变化样本 | 1136 | 146 |
| 最大概率差的均值 | 0.010704 | 0.011986 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.20% | 67.40% |
| 全量 Macro-F1 | 82.88% | 87.13% |

验证集：修复 36 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_link_winner_spam | 63 | 8 |
| lf_first_person_state_ham | 373 | 45 |
| lf_html_entity_chat_ham | 189 | 23 |
| lf_wish_calendar_ham | 214 | 28 |
| lf_personal_plan_ham | 342 | 40 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 848f3143f7ebacd13110e1024df06c9a7cd1a78c80fec9d8242c0bc2e9ef5a22 | ec34b9d4cbb10060c28c3bd3fcc494b6ca3d36b815ff9e1708792385aa26abb7 |
| results/lf_votes.csv | 59bf4ae22128bb892fe8d8d849608256d2faa558665d6e71155d8990410cfb49 | 68b014720c1b7ce3cf6799d51924278c1ba17471fe97ced761e02fb4d5166059 |
| Snorkel/weak_labels.csv | c7c86bcbea486b6064f67274a54e45d2473230d0a8a220d69cdd777fab211df7 | 6cd8a199633ad0f4b8ed58999827447d3e79786cb3767a66868959232866615d |

</details>
