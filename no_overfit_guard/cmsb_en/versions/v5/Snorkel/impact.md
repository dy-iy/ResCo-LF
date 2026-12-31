# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 235 | 37 |
| LF 覆盖 | 568 → 684 | 89 → 112 |
| LF 新增 / 丢失覆盖 | 116 / 0 | 23 / 0 |
| 聚合输出 | 568 → 684 | 89 → 112 |
| 新增 / 丢失输出 | 116 / 0 | 23 / 0 |
| 预测变化样本 | 156 | 29 |
| 类别翻转 | 40 | 6 |
| 投票未变但聚合预测变化 | 40 | 5 |
| LF 冲突 | 11 → 13 | 0 → 1 |
| 概率变化样本 | 628 | 100 |
| 最大概率差的均值 | 0.044634 | 0.058777 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.92% | 29.62% |
| 全量 Macro-F1 | 40.08% | 41.40% |

验证集：修复 13 · 退化 6 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_mkr_girls_banter | 27 | 7 |
| lf_nonsexist_womensday_context | 188 | 24 |
| lf_sexist_disclaimer_negative | 14 | 3 |
| lf_sexist_dislikes_female_role | 7 | 2 |
| lf_sexist_female_appearance_judgement | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7f0a011f9534cd12a5ad797c92d2360159c50006f73a0126e3ad79692eb9ff7b | cec81fcf1958a6c418deb3229b17029f82cc1956aafeca2f4b43d6051e850268 |
| results/lf_votes.csv | 8443fb8be8ba5cc4460f9a50d9a49810029cd272b5b9429b9f882170a48dcaa8 | 3eee81f4197930820f89499bf702753b1bc69dea3856e44a829f4ca97ca9e9ab |
| Snorkel/weak_labels.csv | 5424a5f9f020bd3f48a84b1023665e9c21d94fcb65a790fc5300bb5ced5229c8 | 0f515c549372ee6a910d8514830f32dc797a8c9728df5be2920c9fa1860374db |

</details>
