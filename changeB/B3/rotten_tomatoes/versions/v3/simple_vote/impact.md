# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1672 | 201 |
| LF 覆盖 | 2552 → 3017 | 292 → 358 |
| LF 新增 / 丢失覆盖 | 465 / 0 | 66 / 0 |
| 聚合输出 | 2519 → 2974 | 288 → 354 |
| 新增 / 丢失输出 | 477 / 22 | 66 / 0 |
| 预测变化样本 | 500 | 66 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 65 | 6 → 6 |
| 概率变化样本 | 506 | 67 |
| 最大概率差的均值 | 0.029015 | 0.031064 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.41% | 26.48% |
| 全量 Macro-F1 | 32.49% | 38.52% |

验证集：修复 54 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_craft_praise_lexicon | 1049 | 123 |
| lf_neg_short_dismissal | 241 | 29 |
| lf_neg_quality_lexicon | 462 | 59 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2b79f4840a6a65fece6925adb308f076b792836c290db7477d66e84ae4518dd6 | 307de5905cf63c3c2362c953ff1f688cf6036a2c928ac2560e9e64acf60ac3da |
| results/lf_votes.csv | d55bdc8ec4af7d202f616b43195be6c4ae3820bde52fb7495a2ced62b0530ce3 | ff709c9aa5cc0ace46d2567bd8840df5590bd016eb34e2db252a7c07f7532b3f |
| simple_vote/weak_labels.csv | 28148f7572dce979403ae44c676ad1a8f4f6a2414b84a3bb7533dec299019362 | a47837021f005937e90f08f7d680341bf39b78c861390a0a92d1dbd3bd02455d |

</details>
