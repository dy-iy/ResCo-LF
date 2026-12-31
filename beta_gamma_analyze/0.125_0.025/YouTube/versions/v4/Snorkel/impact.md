# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 726 | 41 |
| LF 覆盖 | 1098 → 1343 | 99 → 108 |
| LF 新增 / 丢失覆盖 | 245 / 0 | 9 / 0 |
| 聚合输出 | 1098 → 1343 | 99 → 108 |
| 新增 / 丢失输出 | 245 / 0 | 9 / 0 |
| 预测变化样本 | 256 | 10 |
| 类别翻转 | 11 | 1 |
| 投票未变但聚合预测变化 | 9 | 0 |
| LF 冲突 | 23 → 24 | 4 → 4 |
| 概率变化样本 | 1044 | 72 |
| 最大概率差的均值 | 0.070606 | 0.061860 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.00% | 88.33% |
| 全量 Macro-F1 | 87.02% | 93.01% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_density_balance_spam | 559 | 38 |
| lf_url_domain_bare_spam | 239 | 8 |
| lf_subscribe_like_cta_spam | 80 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 28fa84eba0119afec0134959482ac9c51956418a6a368a4833b85a89608a6be2 | a6a303379b43274a392df18a5f9639c63c1e3054187e9ce27c0cbdc1bcf55dd1 |
| results/lf_votes.csv | 0aad79da77a83c8821c0f2eb7a93e548f3e1e5a227a64a3dd185f717f446de52 | 7a69e2a1129add1af5f65d0416d4fd515499c79d90a2319cdefa44a3ff0bd4f5 |
| Snorkel/weak_labels.csv | 7248ee09833836bb4e4399fc339a149fb337b8029d37ddeb5337a0cbd1dda373 | ea8b270fb3bbfb99a097a8bdd21e8c214977e497fd68761b7dbbe475b823e96e |

</details>
