# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 850 | 63 |
| LF 覆盖 | 930 → 1271 | 82 → 101 |
| LF 新增 / 丢失覆盖 | 341 / 0 | 19 / 0 |
| 聚合输出 | 930 → 1271 | 82 → 101 |
| 新增 / 丢失输出 | 341 / 0 | 19 / 0 |
| 预测变化样本 | 351 | 22 |
| 类别翻转 | 10 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 21 → 32 | 1 → 3 |
| 概率变化样本 | 1170 | 86 |
| 最大概率差的均值 | 0.103766 | 0.129171 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.50% | 79.17% |
| 全量 Macro-F1 | 72.87% | 85.95% |

验证集：修复 20 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_multi_promo_cooccurrence | 578 | 35 |
| lf_bare_url_spam | 240 | 9 |
| lf_song_reflection_ham | 97 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d16260a35d36b77d10f88a19716ef9e16fff048760b3510c940e1371a6f97067 | cfec47a1473e450ef2a0edcd13444dd68478622b19d278aeeff8612d2888cf92 |
| results/lf_votes.csv | 0e3a47f30cab37a84924132b39ede7b91452822eff6a9af16a690ff6db8fd3cf | 3f352a61316c2762c60b2ba254c13c5cd96ce54ae4312ea7ef0be2c68383e489 |
| Snorkel/weak_labels.csv | cdb9629a003efa5cb17c2051cda629264ff6805c9babc1e1f771b77828c563c3 | 34fb9e449d0214830a69f7f31c47f5b09c9aae953ff47e1cd536b0a8302af1cb |

</details>
