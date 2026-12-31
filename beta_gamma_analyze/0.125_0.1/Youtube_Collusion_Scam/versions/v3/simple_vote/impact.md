# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 279 | 105 |
| LF 覆盖 | 556 → 642 | 183 → 212 |
| LF 新增 / 丢失覆盖 | 86 / 0 | 29 / 0 |
| 聚合输出 | 554 → 639 | 182 → 210 |
| 新增 / 丢失输出 | 87 / 2 | 30 / 2 |
| 预测变化样本 | 89 | 32 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 14 | 2 → 9 |
| 概率变化样本 | 99 | 37 |
| 最大概率差的均值 | 0.037460 | 0.055844 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 65.26% |
| 全量 Macro-F1 | 73.21% | 78.24% |

验证集：修复 25 · 退化 2 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_debate_no_promo | 155 | 65 |
| lf_new_desperate_plea_plus_praise | 90 | 36 |
| lf_new_recruitment_pitch_slogans | 22 | 3 |
| lf_new_video_thesis_questions | 42 | 13 |
| lf_new_channel_banter_no_pitch | 15 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | d32b44034477479ec636f1a630ab80742c6922633382c5a4b84155943472b4e6 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | e3af2ee24abfdaf8c76911c295a769f53a5b305e5b32a01e682ab7724c9d82c7 |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 68f184e1965ccd0d1f8a06062556f564662e39506869209e16b750ccc458615c |

</details>
