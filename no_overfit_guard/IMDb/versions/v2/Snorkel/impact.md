# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6813 | 885 |
| LF 覆盖 | 2815 → 7580 | 337 → 970 |
| LF 新增 / 丢失覆盖 | 4765 / 0 | 633 / 0 |
| 聚合输出 | 2815 → 7580 | 337 → 970 |
| 新增 / 丢失输出 | 4765 / 0 | 633 / 0 |
| 预测变化样本 | 4817 | 642 |
| 类别翻转 | 52 | 9 |
| 投票未变但聚合预测变化 | 2 | 0 |
| LF 冲突 | 46 → 332 | 13 → 52 |
| 概率变化样本 | 7580 | 970 |
| 最大概率差的均值 | 0.154922 | 0.160805 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.08% | 34.56% |
| 全量 Macro-F1 | 21.29% | 49.80% |

验证集：修复 564 · 退化 2 · 新增误标 78


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_neg_net_long | 2477 | 339 |
| lf_pos_craft_praise_tail | 1880 | 240 |
| lf_lex_pos_net_long | 1560 | 197 |
| lf_neg_warning_advice | 1812 | 236 |
| lf_pos_concession_but_recommend | 998 | 131 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bfd2da8951ebdea3b46487c66cd90b1c7a05139f8c8a10b7439ae82d79567212 | c4e38aad4c45661a694a2646126bf8288890f3ecdbfa3a2f4d67784293b86faa |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 5eec199997233a45c97fbeee6ce5c9e6e60241fbfd1449950f158e7ad0143475 |
| Snorkel/weak_labels.csv | 0f2c144ddc167503e13cb1a07d68ed5f96c42434f1a46391cead2a601d9d93b9 | e057056dc9c1d6f000a9e83d311f09a8a2836e8ebdceba051f17d0647cf2f35b |

</details>
