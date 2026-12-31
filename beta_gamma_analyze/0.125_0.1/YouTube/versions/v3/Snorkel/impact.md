# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 612 | 65 |
| LF 覆盖 | 864 → 1118 | 73 → 94 |
| LF 新增 / 丢失覆盖 | 255 / 1 | 22 / 1 |
| 聚合输出 | 864 → 1118 | 73 → 94 |
| 新增 / 丢失输出 | 255 / 1 | 22 / 1 |
| 预测变化样本 | 265 | 24 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 6 | 0 |
| LF 冲突 | 1 → 3 | 1 → 1 |
| 概率变化样本 | 945 | 74 |
| 最大概率差的均值 | 0.096414 | 0.116493 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 74.17% |
| 全量 Macro-F1 | 71.28% | 82.36% |

验证集：修复 20 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_short_nonpromo_utterance_ham | 367 | 44 |
| lf_checkout_directive_nolink | 204 | 13 |
| lf_song_age_nostalgia_ham | 26 | 3 |
| lf_beggar_thumbup_spam | 20 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | 929db160d3af07bea8730949639ef9151efe43c03c9e1b2caa74f75cf2d6a6b9 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | ed00e02e12b178bef46ca30d6c3f14e138f20c1f76f912caf63f5b5a1e2c08af |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | 2cee872b592dc3e71e58a6daa6f7be043892354590ce7aa38b8d6686c84ef11c |

</details>
