# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 16031 | 2092 |
| LF 覆盖 | 21199 → 23910 | 2714 → 3062 |
| LF 新增 / 丢失覆盖 | 2921 / 210 | 367 / 19 |
| 聚合输出 | 20312 → 22774 | 2603 → 2922 |
| 新增 / 丢失输出 | 3453 / 991 | 441 / 122 |
| 预测变化样本 | 4781 | 614 |
| 类别翻转 | 337 | 51 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2033 → 3134 | 244 → 411 |
| 概率变化样本 | 6304 | 805 |
| 最大概率差的均值 | 0.087807 | 0.090137 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.24% | 69.37% |
| 全量 Macro-F1 | 69.88% | 78.18% |

验证集：修复 413 · 退化 66 · 新增误标 79


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_warm_lexicon_balance | 1276 | 153 |
| lf_neg_call_wait_lexbalance | 7013 | 914 |
| lf_neg_expectation_gap_balance | 3741 | 459 |
| lf_pos_value_recommend_balance | 6297 | 879 |
| lf_neg_wait_or_charge_pattern | 2375 | 296 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5d5ed21a265d45fa5d02508be0b5b5b737bbd8722d42bec48da3f2b13b245c16 | bd61d88ac75737f72a2bfbbd61dcefcdbbcfc7cd88a7f96352e49e888daf807e |
| results/lf_votes.csv | 2c108978ade609569693ad13560210f1308a87bb831bd39126cab1a84321fa43 | 72a322f5e760d65d74ec107ac365e0a6a6286353043ab72dce12a9477c8c23d0 |
| simple_vote/weak_labels.csv | e5c443df9db6c0bae68efe129364fb439ae5edd2a591e1467f13b7d1548d1b33 | 27dd3771eeaf7aca40de58f0b243320ea0a21bd8d9e413eab78aaeb0f57e0fda |

</details>
