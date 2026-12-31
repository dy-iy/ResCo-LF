# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 340 | 27 |
| LF 覆盖 | 1118 → 1191 | 94 → 100 |
| LF 新增 / 丢失覆盖 | 73 / 0 | 6 / 0 |
| 聚合输出 | 1118 → 1191 | 94 → 100 |
| 新增 / 丢失输出 | 73 / 0 | 6 / 0 |
| 预测变化样本 | 75 | 6 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 3 → 7 | 1 → 1 |
| 概率变化样本 | 1054 | 77 |
| 最大概率差的均值 | 0.043320 | 0.058040 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.17% | 79.17% |
| 全量 Macro-F1 | 82.36% | 85.85% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_imperative_lexicon | 274 | 18 |
| lf_song_appreciation_ham | 48 | 8 |
| lf_video_link_engagement_spam | 26 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 929db160d3af07bea8730949639ef9151efe43c03c9e1b2caa74f75cf2d6a6b9 | b6b7b7aeb953be645d68909ffab9e6b3f8fbffb7c09d184db640d9b94003fadd |
| results/lf_votes.csv | ed00e02e12b178bef46ca30d6c3f14e138f20c1f76f912caf63f5b5a1e2c08af | b70960da8f6b95e4fedcd672768fb6f53c73c655392e5abb6ce754a31085cde2 |
| Snorkel/weak_labels.csv | 2cee872b592dc3e71e58a6daa6f7be043892354590ce7aa38b8d6686c84ef11c | 584ea902a6b040ddc261d31dae9895ca13e26333318dff894f1df844d2b287c6 |

</details>
