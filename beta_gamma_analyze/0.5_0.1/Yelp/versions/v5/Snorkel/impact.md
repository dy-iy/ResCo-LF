# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 5805 | 759 |
| LF 覆盖 | 22279 → 23193 | 2856 → 2988 |
| LF 新增 / 丢失覆盖 | 1086 / 172 | 154 / 22 |
| 聚合输出 | 22279 → 23193 | 2856 → 2988 |
| 新增 / 丢失输出 | 1086 / 172 | 154 / 22 |
| 预测变化样本 | 1799 | 231 |
| 类别翻转 | 541 | 55 |
| 投票未变但聚合预测变化 | 78 | 6 |
| LF 冲突 | 2292 → 2799 | 267 → 347 |
| 概率变化样本 | 14821 | 1827 |
| 最大概率差的均值 | 0.040425 | 0.041181 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.29% | 69.55% |
| 全量 Macro-F1 | 73.19% | 77.27% |

验证集：修复 181 · 退化 19 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_mild_caveat_net | 660 | 78 |
| lf_neg_food_taste_defect | 4319 | 580 |
| lf_neg_past_great_downhill | 479 | 59 |
| lf_neg_contrast_tail_turn | 852 | 97 |
| lf_neg_longtext_net_verdict | 900 | 110 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 40adb6746f7962878a7a1ee6dc5c0732b710c727e90e5b28552394c9c81798bd | 3eede00cd704f2f304578f570ba2b64e2640be5e053ea9f4a78471b71f9713b6 |
| results/lf_votes.csv | 581353ef45d8196ca55c5d4570b983ce1a79339afef7375c6f089486a7cc395c | 509310763525196283ac62cb9487d2931a7cd593ba22b5ec7da98e07a84898ba |
| Snorkel/weak_labels.csv | 34459bccc6ec920e93b609c7db4416cc451de3b6ec2a17d1e74c8a82512169bc | b510ca14f2c80de2864a9680c9ecdab932acb387c5bbfae8eaf4f1d508d37b9f |

</details>
