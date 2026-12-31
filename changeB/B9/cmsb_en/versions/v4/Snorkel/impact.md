# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 86 | 13 |
| LF 覆盖 | 612 → 644 | 83 → 87 |
| LF 新增 / 丢失覆盖 | 48 / 16 | 8 / 4 |
| 聚合输出 | 612 → 644 | 83 → 87 |
| 新增 / 丢失输出 | 48 / 16 | 8 / 4 |
| 预测变化样本 | 65 | 12 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 8 | 0 → 0 |
| 概率变化样本 | 582 | 84 |
| 最大概率差的均值 | 0.013191 | 0.015707 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.77% | 26.54% |
| 全量 Macro-F1 | 38.77% | 39.55% |

验证集：修复 5 · 退化 3 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_mkr_banter | 19 | 4 |
| lf_new_sexist_negative_trait | 21 | 3 |
| lf_new_nonsexist_antisexist_condemn | 3 | 2 |
| lf_new_sexist_notsexist_hashtag | 37 | 4 |
| lf_new_sexist_lady_propriety | 9 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bba015957ccf53b6a3fec8871c1956a89cd35085311b72d3917fedc4745f1933 | 773a0962a0062deaa42250efb9032e499cec22c2d0633faa2546cff1de9ef8e9 |
| results/lf_votes.csv | 6c651bf717cef1d75b0f62678b8ed05daa856f7dfe169556bb3cddc2d17a24d1 | 250f9d2731fdc9b3a4421c435790bc97db0d21e2ad6a72990289260695285684 |
| Snorkel/weak_labels.csv | 560307cb4caf2a949f73753d6603e70263da7ffa6965de2be0ec301f873ac212 | 2d3576d2816f9050ab4ce647c09580da72ff5e14f5288317dce4df3424537bac |

</details>
