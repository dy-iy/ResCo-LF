# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1039 | 170 |
| LF 覆盖 | 2607 → 3008 | 405 → 468 |
| LF 新增 / 丢失覆盖 | 678 / 277 | 108 / 45 |
| 聚合输出 | 2579 → 2981 | 400 → 462 |
| 新增 / 丢失输出 | 690 / 288 | 110 / 48 |
| 预测变化样本 | 992 | 160 |
| 类别翻转 | 14 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 31 → 29 | 5 → 6 |
| 概率变化样本 | 992 | 160 |
| 最大概率差的均值 | 0.035905 | 0.040500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.90% | 21.45% |
| 全量 Macro-F1 | 31.30% | 36.37% |

验证集：修复 106 · 退化 15 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 26 | 7 |
| lf_sexist_ideology_objectification | 294 | 44 |
| lf_rs_not_sexist_profanity_nogender | 662 | 103 |
| lf_rs_sexist_female_morality_policing | 31 | 8 |
| lf_rs_sexist_women_group_generalization | 40 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 988d94d1f9e93375ffb13bd52c5a65b06e56984e31e5ea59105df3566a520459 | 1a2b8bbd1315bfc5c0d8f9fa76e2d0e389419a4b0a236d49fae282e98b6aea31 |
| results/lf_votes.csv | 5f57b38e4c3e12cc0a61f8db8e80b40f38729cc8bf76159c47fccc7a966d8992 | 0720ac2b2986bd97a0c0c1d9d3e978d345d4e18a5de11a869f61de522a194446 |
| simple_vote/weak_labels.csv | 81593550d7454106ebce5acbc93ed3cc6bec0072f202add29098eb9d620aa161 | a03440611469b83b10d9bc6861c373fd496d01ab0cb2b704f25a3ea0d5247f3d |

</details>
