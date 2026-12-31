# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1685 | 220 |
| LF 覆盖 | 5590 → 6164 | 796 → 875 |
| LF 新增 / 丢失覆盖 | 574 / 0 | 79 / 0 |
| 聚合输出 | 5590 → 6164 | 796 → 875 |
| 新增 / 丢失输出 | 574 / 0 | 79 / 0 |
| 预测变化样本 | 587 | 79 |
| 类别翻转 | 13 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 44 → 77 | 4 → 4 |
| 概率变化样本 | 2356 | 323 |
| 最大概率差的均值 | 0.002475 | 0.001054 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.56% | 53.50% |
| 全量 Macro-F1 | 54.58% | 56.76% |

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
| Snorkel/metrics.json | c9f7d587e1899f5aa1fdb4592e4da02983419e7f4097183bbf2c844eb4d548cf | 518cc9052634ef7fb570aee38c61beb49ebb7974d791b397ddfbe8b05bb50ce9 |
| results/lf_votes.csv | 5196421021487a74824980c778067f5041f074c03dd7baadd1f284cef848b7bb | 8f99bbce5e17a775b4daa628bc262ba90d8cee27a6bdf959d8354a2702bbab72 |
| Snorkel/weak_labels.csv | e0bf2157802e8ca4eac4d25c07a452134d8985bb3dad7dfbe0476444f7574935 | c0fbdc171febee81b85b6b526c1c3d8c065fe12b800e1fa0d2cf024148c78579 |

</details>
