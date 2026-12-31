# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1295 | 140 |
| LF 覆盖 | 2209 → 2794 | 261 → 318 |
| LF 新增 / 丢失覆盖 | 585 / 0 | 57 / 0 |
| 聚合输出 | 2209 → 2794 | 261 → 318 |
| 新增 / 丢失输出 | 585 / 0 | 57 / 0 |
| 预测变化样本 | 843 | 86 |
| 类别翻转 | 258 | 29 |
| 投票未变但聚合预测变化 | 236 | 27 |
| LF 冲突 | 20 → 41 | 1 → 2 |
| 概率变化样本 | 2158 | 248 |
| 最大概率差的均值 | 0.025209 | 0.024318 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.20% | 63.20% |
| 全量 Macro-F1 | 61.76% | 85.27% |

验证集：修复 85 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_question_personal_nodigit | 865 | 90 |
| lf_spam_adult_ring_cost | 6 | 4 |
| lf_ham_im_statement | 454 | 47 |
| lf_ham_just_social | 85 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d762571a6b4d93ea3fce931b4f7ac787c00f30610cd013768ee9e3e5286c4c9d | 22c820fff41987a27d5b59e82020fae30ec19acb31fce44787ab7a9841844a8c |
| results/lf_votes.csv | d0c8c9d2f6ad747fcbd362a6044b11ae5a863216c1943201a050f0f895b850b5 | 1b8cccd26a423f66a635769f60b2165085e918731304149b50c2bea0fd90d17f |
| Snorkel/weak_labels.csv | 267ac9d226ac3d8a8dc2b4ae08449b6db21e9d8337ab9f60b216bb2b04714cb9 | 5bed9d614bad219e6dab8949b5f1c3b64824a5107aee805bebfdc938f39526b1 |

</details>
