# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6813 | 885 |
| LF 覆盖 | 2815 → 7580 | 337 → 970 |
| LF 新增 / 丢失覆盖 | 4765 / 0 | 633 / 0 |
| 聚合输出 | 2771 → 7396 | 324 → 944 |
| 新增 / 丢失输出 | 4684 / 59 | 630 / 10 |
| 预测变化样本 | 4748 | 641 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 332 | 13 → 52 |
| 概率变化样本 | 4835 | 651 |
| 最大概率差的均值 | 0.119146 | 0.127427 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.68% | 34.04% |
| 全量 Macro-F1 | 20.68% | 49.42% |

验证集：修复 561 · 退化 2 · 新增误标 70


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
| simple_vote/metrics.json | 214c580283b09988f1e51972bcc8037c0a03f13d05c054b39110d415c40fccea | 4dd73bf5248481ff3491858dd89f1d2bd6c1a26cd5f20969ba0cdaa34f8f678f |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 5eec199997233a45c97fbeee6ce5c9e6e60241fbfd1449950f158e7ad0143475 |
| simple_vote/weak_labels.csv | 5b194fca1e687d65a15177fd30f3f038d89604534fe7ff0cef1f4bf84630c113 | a2f150d1d9c6aaa4d1f790b1e47a761d4fb0a1db84c1201b2799915025b88bd7 |

</details>
