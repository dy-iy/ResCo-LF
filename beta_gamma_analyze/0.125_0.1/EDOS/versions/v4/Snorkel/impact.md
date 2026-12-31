# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1893 | 272 |
| LF 覆盖 | 1711 → 2423 | 267 → 363 |
| LF 新增 / 丢失覆盖 | 724 / 12 | 100 / 4 |
| 聚合输出 | 1711 → 2423 | 267 → 363 |
| 新增 / 丢失输出 | 724 / 12 | 100 / 4 |
| 预测变化样本 | 834 | 118 |
| 类别翻转 | 98 | 14 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 8 → 20 | 2 → 1 |
| 概率变化样本 | 2435 | 367 |
| 最大概率差的均值 | 0.021434 | 0.021796 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.15% | 14.50% |
| 全量 Macro-F1 | 12.62% | 18.49% |

验证集：修复 90 · 退化 3 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_citation_context | 21 | 6 |
| lf_new_url_neutral_no_slur | 1597 | 225 |
| lf_new_female_generalization_derogation | 129 | 16 |
| lf_new_manosphere_lexicon | 139 | 19 |
| lf_new_emasculation_simile | 45 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 600635ead944a3529a72596fccb6907de044c18dd9f3ee7484adf295761f0c55 | 44ec495d38a4098011a79e41a5ea1c1f9ac603a8db9e40c71cd37e15112ef6a0 |
| results/lf_votes.csv | e8db4ee788ebf67a4912c48ce623b055af07b0a0e61865d641c684cf8524261b | 9dfb0b60e8d4b53f14c4d3096b9af30a6b8f389244f8255be16c7c66b7da2fbc |
| Snorkel/weak_labels.csv | fb83acddbcd964261d56317f9ec10bdba69919271c9910b36d4228090c7ef435 | a68fa99cf307b5990fe4702e38b4c4fbdf2f6a852d0339953ffca145d42c1109 |

</details>
