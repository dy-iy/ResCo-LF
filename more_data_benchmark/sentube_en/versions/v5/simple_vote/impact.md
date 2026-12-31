# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1685 | 220 |
| LF 覆盖 | 5590 → 6164 | 796 → 875 |
| LF 新增 / 丢失覆盖 | 574 / 0 | 79 / 0 |
| 聚合输出 | 5585 → 6144 | 795 → 874 |
| 新增 / 丢失输出 | 574 / 15 | 79 / 0 |
| 预测变化样本 | 591 | 79 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 44 → 77 | 4 → 4 |
| 概率变化样本 | 610 | 79 |
| 最大概率差的均值 | 0.026544 | 0.024657 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.56% | 54.49% |
| 全量 Macro-F1 | 77.82% | 80.02% |

验证集：修复 79 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_car_spec_comment | 281 | 59 |
| lf_howto_instruction | 342 | 41 |
| lf_topic_opinion_net | 1022 | 105 |
| lf_skeptical_disbelief | 188 | 29 |
| lf_short_get_suggestion | 21 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 83da80c4c70cb8a600bd2b4afd2ba699242eb2b921e4e28de2c47ca05b816b07 | d0110ca561b37e954667d9574eaf26cbc32219616ceec8aca7628134f9dad217 |
| results/lf_votes.csv | 5196421021487a74824980c778067f5041f074c03dd7baadd1f284cef848b7bb | 8f99bbce5e17a775b4daa628bc262ba90d8cee27a6bdf959d8354a2702bbab72 |
| simple_vote/weak_labels.csv | 385d53a64cbf52fc4d334a927ae6c994406e9e3d2d15d48a29404ed223494b1a | 19672df6594f8588a214f0a5bcf6e093b0541ef3432490539f4dc4d041048131 |

</details>
