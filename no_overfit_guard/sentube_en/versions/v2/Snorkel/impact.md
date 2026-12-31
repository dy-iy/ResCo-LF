# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1185 | 232 |
| LF 覆盖 | 961 → 1759 | 77 → 262 |
| LF 新增 / 丢失覆盖 | 864 / 66 | 195 / 10 |
| 聚合输出 | 961 → 1759 | 77 → 262 |
| 新增 / 丢失输出 | 864 / 66 | 195 / 10 |
| 预测变化样本 | 931 | 205 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 39 | 2 → 3 |
| 概率变化样本 | 1820 | 271 |
| 最大概率差的均值 | 0.002854 | 0.004660 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.37% | 15.29% |
| 全量 Macro-F1 | 12.65% | 21.80% |

验证集：修复 183 · 退化 8 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 111 | 16 |
| lf_reward_code_scam | 37 | 9 |
| lf_shortlink_referral | 9 | 4 |
| lf_short_product_question | 903 | 119 |
| lf_banter_insult_short | 189 | 100 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2989317b5dd54c72cfedf49ee025bec70a3ab343593aaa583b8e0ce6484b5022 | c1cca6bda62bbb6237e821ac8a57f324ce87e293dd51ab2f75edf7232a6a0cea |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 678099bbfc2ea0854520ebb084648c848dcad01ba0a4e7ff212044d3c3f8ae8b |
| Snorkel/weak_labels.csv | 5bd00ede71544ea5ad5dd026332b1e913ded83f3832eb232505bd0e74a6c58b2 | d0fcada4551e8f1f2c47e14de9023c2a860ebe85569cf426402cfd34800e818b |

</details>
