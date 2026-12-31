# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 840 | 119 |
| LF 覆盖 | 466 → 1123 | 64 → 153 |
| LF 新增 / 丢失覆盖 | 658 / 1 | 93 / 4 |
| 聚合输出 | 463 → 1106 | 63 → 152 |
| 新增 / 丢失输出 | 660 / 17 | 94 / 5 |
| 预测变化样本 | 678 | 100 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 18 | 1 → 1 |
| 概率变化样本 | 678 | 100 |
| 最大概率差的均值 | 0.185866 | 0.194231 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.00% | 50.00% |
| 全量 Macro-F1 | 32.20% | 62.38% |

验证集：修复 79 · 退化 1 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_womens_day | 46 | 8 |
| lf_nonsexist_no_women_day_tags | 6 | 6 |
| lf_nonsexist_no_gender_cues | 451 | 60 |
| lf_sexist_gender_neg_balance | 332 | 48 |
| lf_sexist_callme_disclaimer | 42 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 65c2b5ecbe9dc4bb78519dc66fbd602470f1f05be0661eb5fb48c70bc35120ef | 3f120ad0b8beeec5f048eb9fa9ca963bb601d9e2e55c9e32f29d7fb83558b13b |
| results/lf_votes.csv | be115c110312437c9ace42a4531d73cc998bd105900e3a60312c7705f67c4847 | b82fc456946d03b12d343b1e2d40f151e0c040a124cf167dbb2d5b71c443456b |
| simple_vote/weak_labels.csv | 81bacaa96748ad091d4a50eba0815d926ef957d905a8fc4f1bf0726fe9c37a30 | b7e3992f00b1968459ea42e7f1f07166b5ec5bcda6a59c1911712176507d8156 |

</details>
