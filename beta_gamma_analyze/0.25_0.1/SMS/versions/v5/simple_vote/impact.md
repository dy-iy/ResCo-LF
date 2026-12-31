# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1926 | 205 |
| LF 覆盖 | 3008 → 3516 | 354 → 407 |
| LF 新增 / 丢失覆盖 | 508 / 0 | 53 / 0 |
| 聚合输出 | 3002 → 3507 | 354 → 407 |
| 新增 / 丢失输出 | 508 / 3 | 53 / 0 |
| 预测变化样本 | 514 | 53 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 25 | 1 → 1 |
| 概率变化样本 | 514 | 53 |
| 最大概率差的均值 | 0.056260 | 0.053000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.20% | 80.60% |
| 全量 Macro-F1 | 88.24% | 92.22% |

验证集：修复 52 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_discourse_lexicon_balance | 1376 | 154 |
| lf_ham_informal_style_no_promo | 767 | 84 |
| lf_ham_personal_pronoun_update | 908 | 89 |
| lf_ham_informal_neg_question | 399 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cbe34ca381b8c013f2ae5901af2847a3324b7676ede721975bd4878adf31fac2 | 6ac6ca778b3d8f3665e1fd86e8dd0bb29de95d00d745cfa828eaa217011f6adb |
| results/lf_votes.csv | caf139f732a606a5a9f0df4758cf2f6dd34a2cd53213a8b2fcae0e9c3e83953b | 7f235004177e784bdecb221416d2a08a8630029b65664a34e06dcf0f46eaa625 |
| simple_vote/weak_labels.csv | 097ce44356f58b0ee72d23779ce64179b4ee99852fd4e4f71eef125b2b82e67f | 2e04883a118143b7d70cc8446e847fd1748a1a3f4189e1479ed0e52de3d31c97 |

</details>
