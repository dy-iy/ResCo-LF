# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1431 | 175 |
| LF 覆盖 | 8317 → 8492 | 1249 → 1267 |
| LF 新增 / 丢失覆盖 | 175 / 0 | 18 / 0 |
| 聚合输出 | 8317 → 8492 | 1249 → 1267 |
| 新增 / 丢失输出 | 175 / 0 | 18 / 0 |
| 预测变化样本 | 175 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 50 → 52 | 3 → 3 |
| 概率变化样本 | 6273 | 985 |
| 最大概率差的均值 | 0.000601 | 0.000482 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.72% | 77.84% |
| 全量 Macro-F1 | 61.41% | 61.76% |

验证集：修复 18 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_disagreement_correction | 511 | 91 |
| lf_tech_help_question | 475 | 35 |
| lf_conversational_mention_reply | 144 | 21 |
| lf_viewer_test_request | 477 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6eb6af182181c641304315a0af9ad89eb6e4031a15e1dceb03d84fd457ade72d | 5aa3d5699fe07e6aea27e82a90976e29c66eebb4bec4fe1563f086e97e1d14c2 |
| results/lf_votes.csv | a9e02f78c8942c715e6b7030d1bd2bf3ec188ca0dd577f6a9cb0abe122d6b141 | 74994a3ee83db5034b08b480cff17f9a3e5b575d621950b0d4cacc0910aceb6f |
| Snorkel/weak_labels.csv | 94b1c697dced3dbe5d34810785ebe3b92ba1e7f83095a3d67d3fcfdae109b2f1 | f954ee1435063cff5ffcbfe55ad4561df988125d576daf60d7fa094d450895b4 |

</details>
