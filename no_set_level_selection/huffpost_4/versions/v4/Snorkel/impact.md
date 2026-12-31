# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1602 | 232 |
| LF 覆盖 | 4988 → 5783 | 732 → 859 |
| LF 新增 / 丢失覆盖 | 795 / 0 | 127 / 0 |
| 聚合输出 | 4988 → 5783 | 732 → 859 |
| 新增 / 丢失输出 | 795 / 0 | 127 / 0 |
| 预测变化样本 | 960 | 141 |
| 类别翻转 | 165 | 14 |
| 投票未变但聚合预测变化 | 52 | 5 |
| LF 冲突 | 196 → 304 | 29 → 37 |
| 概率变化样本 | 5783 | 859 |
| 最大概率差的均值 | 0.078030 | 0.082875 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.78% | 41.22% |
| 全量 Macro-F1 | 50.40% | 56.86% |

验证集：修复 123 · 退化 3 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_workplace_lex | 761 | 109 |
| lf_world_global_affairs_lex | 298 | 52 |
| lf_scitech_discovery_ancient | 484 | 59 |
| lf_biz_career_advice_struct | 139 | 23 |
| lf_biz_marketing_customers | 134 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 40550d3e801c2b67d9dd058c7a227195a3f66819692dc1bc6c1b52600f1a9a0b | bd0931242895f798027f20964ab8f0a1da6c1afa11b81ff31963c6184fbafda2 |
| results/lf_votes.csv | 9841dd529b841d38980a508ca9fc9adc7ab9df96ff4d670b631cd6317576cc9b | 4e5fe9e3d7888f27ac5b679bfb4d7f88ff36e54d510a9e181fff2743e490a591 |
| Snorkel/weak_labels.csv | 75f679374a10f04ff947360f01eb300d68a2ca4aae670526fccfdb79a95768cc | 3056bbf3f2917e9e3982470e9e7eddfb766d8513d1d8804bced4d546358b5272 |

</details>
