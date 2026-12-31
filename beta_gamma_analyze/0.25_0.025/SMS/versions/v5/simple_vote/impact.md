# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1346 | 142 |
| LF 覆盖 | 3340 → 3522 | 374 → 397 |
| LF 新增 / 丢失覆盖 | 182 / 0 | 23 / 0 |
| 聚合输出 | 3321 → 3503 | 373 → 394 |
| 新增 / 丢失输出 | 182 / 0 | 22 / 1 |
| 预测变化样本 | 182 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 38 → 48 | 2 → 5 |
| 概率变化样本 | 191 | 23 |
| 最大概率差的均值 | 0.020213 | 0.022333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.20% | 78.40% |
| 全量 Macro-F1 | 89.58% | 91.51% |

验证集：修复 22 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_adult_promo | 76 | 9 |
| lf_ham_relation_narrative | 1064 | 101 |
| lf_ya_affirm_ham | 193 | 27 |
| lf_ham_feel_vent | 113 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8210559321a1c8531f33b1deebc28d9f3e575182a635db9c9903f1a48b353ada | 1218b672f4f563bccddec76ea9d96540ad9a0b6b6118979fd6f57e1fb86db338 |
| results/lf_votes.csv | 685df0e81e2ddc519bb4f48837840454fcfddcabcb5ce03df402a372b89a022a | a69589397f802bb83b8e4abaead7e3337b4ebed1d81de48ba11074c37921d61c |
| simple_vote/weak_labels.csv | fc85ef97b9dfe4cd1b9ed11006b11b9ee71da0db802f0066340e2063ecc45d20 | 1f7ce798051ab06a9c04cd886a3ad0a7b52e9d862bfe5e290ed97807b403ef9d |

</details>
