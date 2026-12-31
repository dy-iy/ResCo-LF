# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9808 | 1234 |
| LF 覆盖 | 2815 → 10345 | 337 → 1293 |
| LF 新增 / 丢失覆盖 | 7530 / 0 | 956 / 0 |
| 聚合输出 | 2815 → 10345 | 337 → 1293 |
| 新增 / 丢失输出 | 7530 / 0 | 956 / 0 |
| 预测变化样本 | 7581 | 965 |
| 类别翻转 | 51 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 487 | 13 → 72 |
| 概率变化样本 | 10345 | 1293 |
| 最大概率差的均值 | 0.196291 | 0.196227 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.08% | 44.72% |
| 全量 Macro-F1 | 21.29% | 58.52% |

验证集：修复 819 · 退化 3 · 新增误标 146


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 334 | 42 |
| lf_pos_net_tail | 5656 | 715 |
| lf_neg_net_tail | 1964 | 258 |
| lf_neg_verdict_phrase | 1530 | 195 |
| lf_neg_contrast_conclusion | 934 | 139 |
| lf_pos_verdict_phrase | 2523 | 268 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bfd2da8951ebdea3b46487c66cd90b1c7a05139f8c8a10b7439ae82d79567212 | 0fe487b1b43053eac961c450ec0b693ddd3440ab8fe3535061178174dfd7932e |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 77dd58559ac88c0f9dc7cc6e56c6dd7118ee01d0e815944a8e54abc94f333f82 |
| Snorkel/weak_labels.csv | 0f2c144ddc167503e13cb1a07d68ed5f96c42434f1a46391cead2a601d9d93b9 | ae5b121bee7a11a0a194c761f3a9fd36b249d574102ec65b09db4c353e50436a |

</details>
