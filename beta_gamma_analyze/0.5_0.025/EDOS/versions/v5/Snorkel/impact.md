# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3768 | 582 |
| LF 覆盖 | 2384 → 5635 | 365 → 853 |
| LF 新增 / 丢失覆盖 | 3253 / 2 | 491 / 3 |
| 聚合输出 | 2384 → 5635 | 365 → 853 |
| 新增 / 丢失输出 | 3253 / 2 | 491 / 3 |
| 预测变化样本 | 3392 | 518 |
| 类别翻转 | 137 | 24 |
| 投票未变但聚合预测变化 | 133 | 24 |
| LF 冲突 | 23 → 98 | 3 → 17 |
| 概率变化样本 | 5637 | 856 |
| 最大概率差的均值 | 0.064098 | 0.067862 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.85% | 34.55% |
| 全量 Macro-F1 | 15.69% | 33.79% |

验证集：修复 415 · 退化 1 · 新增误标 100


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 4 | 4 |
| lf_new_not_sexist_nongendered_profanity | 2679 | 404 |
| lf_new_sexist_resource_hypergamy | 47 | 11 |
| lf_new_not_sexist_gender_discussion_cue | 1336 | 211 |
| lf_new_sexist_dehumanizing_metaphor | 29 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6e89b6799e6ac03836f567cb1dd874ef18ca701d06b2a386f89ad8c92bc3e209 | 5db7326d74f608c26a63d1069fc62a128d9ace954d2ababe782127fdf9e01c97 |
| results/lf_votes.csv | 93ce2b6ecef92c3207482767cf1eb1f11eae105f0711b7651a8bf24ec8660fc7 | b2cffd0c9173558c92dc0094b384c573c7965980cf3f7efde5d363feb9bf8d6d |
| Snorkel/weak_labels.csv | 70cd10b04dd5eb7bc039b37e29fe83382ce1a84b1b80096fc1d5ce5172f46aa7 | 40e55e3b48a7fcd6cfdc6288e1310d546b137928fe0b5757a6e01997af383025 |

</details>
