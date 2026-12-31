# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 279 | 105 |
| LF 覆盖 | 556 → 642 | 183 → 212 |
| LF 新增 / 丢失覆盖 | 86 / 0 | 29 / 0 |
| 聚合输出 | 556 → 642 | 183 → 212 |
| 新增 / 丢失输出 | 86 / 0 | 29 / 0 |
| 预测变化样本 | 86 | 29 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 14 | 2 → 9 |
| 概率变化样本 | 441 | 144 |
| 最大概率差的均值 | 0.034339 | 0.047839 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 65.91% |
| 全量 Macro-F1 | 73.46% | 78.73% |

验证集：修复 24 · 退化 0 · 新增误标 5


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
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | 698c11cb3eb45ba5a514e0c8b2e26c6b1d7b2e394fc3eea1fa77007b85f143e5 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | e3af2ee24abfdaf8c76911c295a769f53a5b305e5b32a01e682ab7724c9d82c7 |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | 0082c367b5b09dfb1af8934ae2525bb5de44edb169855c5a5e4bb602918ee0d3 |

</details>
