# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 110 | 11 |
| LF 覆盖 | 1343 → 1365 | 108 → 112 |
| LF 新增 / 丢失覆盖 | 22 / 0 | 4 / 0 |
| 聚合输出 | 1343 → 1365 | 108 → 112 |
| 新增 / 丢失输出 | 22 / 0 | 4 / 0 |
| 预测变化样本 | 22 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 40 | 4 → 5 |
| 概率变化样本 | 352 | 25 |
| 最大概率差的均值 | 0.005070 | 0.009906 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 88.33% | 90.83% |
| 全量 Macro-F1 | 93.01% | 94.00% |

验证集：修复 3 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_critical_opinion_no_promo_ham | 11 | 2 |
| lf_repetitive_phrase_spam | 63 | 7 |
| lf_thumbs_watch_year_bait_spam | 36 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a6a303379b43274a392df18a5f9639c63c1e3054187e9ce27c0cbdc1bcf55dd1 | 593d58720a5c5e030c57dd5641012202cb0038da6672816b12ef74360d5119d7 |
| results/lf_votes.csv | 7a69e2a1129add1af5f65d0416d4fd515499c79d90a2319cdefa44a3ff0bd4f5 | f178b1d70b6937adce031a1daedc207e63907cfa178396a05b49779e9067bfe8 |
| Snorkel/weak_labels.csv | ea8b270fb3bbfb99a097a8bdd21e8c214977e497fd68761b7dbbe475b823e96e | 4cf921c0d6ec9ae2d2c05d0948edae6f564c1240bcef63367b75181d0d63e571 |

</details>
