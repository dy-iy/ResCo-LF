# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 735 | 94 |
| LF 覆盖 | 2345 → 2575 | 273 → 308 |
| LF 新增 / 丢失覆盖 | 230 / 0 | 35 / 0 |
| 聚合输出 | 2329 → 2558 | 272 → 308 |
| 新增 / 丢失输出 | 230 / 1 | 36 / 0 |
| 预测变化样本 | 231 | 36 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 27 → 32 | 1 → 1 |
| 概率变化样本 | 236 | 36 |
| 最大概率差的均值 | 0.025523 | 0.035333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.20% | 61.40% |
| 全量 Macro-F1 | 79.31% | 84.16% |

验证集：修复 36 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_adult_premium_spam | 18 | 4 |
| lf_casual_negation_ham | 314 | 37 |
| lf_ya_short_affirm_ham | 257 | 38 |
| lf_personal_emotion_ham | 200 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | caab687486a93f708d99475c11e076af8eb4e784dd63baf7c740c4b7b41562ea | 60d07e296dad4858dc92f8cce5ee319691c1c0ce1e519a35dd812c562a0c508b |
| results/lf_votes.csv | 691c63c13ceb4eb662f338ccd7e99e92d283e2d25e53872c5638ac063bb24fa0 | a1e57a72402274e423eb30f22c4e1ccfe6424af38dc3b995d5108330cf83d473 |
| simple_vote/weak_labels.csv | bd713104c8788d0dc9a1eb6471efda41bef7b71fc1e9851d4eae8742642113b6 | 8f381fa71e4323dd7896bd39eb7316189e912623b035432b44688cb16c47364b |

</details>
