# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1108 | 103 |
| LF 覆盖 | 2934 → 3237 | 339 → 363 |
| LF 新增 / 丢失覆盖 | 303 / 0 | 24 / 0 |
| 聚合输出 | 2934 → 3237 | 339 → 363 |
| 新增 / 丢失输出 | 303 / 0 | 24 / 0 |
| 预测变化样本 | 308 | 24 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 30 → 35 | 3 → 3 |
| 概率变化样本 | 1489 | 172 |
| 最大概率差的均值 | 0.010137 | 0.006812 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.40% | 72.20% |
| 全量 Macro-F1 | 87.13% | 89.12% |

验证集：修复 24 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_question_informal_ham | 568 | 56 |
| lf_personal_narrative_firstperson_ham | 284 | 20 |
| lf_informal_net_polarity_ham | 333 | 34 |
| lf_plan_ready_time_ham | 84 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ec34b9d4cbb10060c28c3bd3fcc494b6ca3d36b815ff9e1708792385aa26abb7 | 5d097f9db543090b531fd6eec4f613bfa4aa0c59bc68d5b10a8e3ceb55f0b6ff |
| results/lf_votes.csv | 68b014720c1b7ce3cf6799d51924278c1ba17471fe97ced761e02fb4d5166059 | 230f95e84545af19268ef4544226cf713b7a25f37663bf5ef59fd52295f09d96 |
| Snorkel/weak_labels.csv | 6cd8a199633ad0f4b8ed58999827447d3e79786cb3767a66868959232866615d | 9bcd3369d5348d3965c2dd3e28987d591c60a718c3ba9b2679552e37de71de85 |

</details>
