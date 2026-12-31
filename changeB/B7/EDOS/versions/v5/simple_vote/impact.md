# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 2518 | 377 |
| LF 覆盖 | 4286 → 5492 | 633 → 803 |
| LF 新增 / 丢失覆盖 | 1248 / 42 | 178 / 8 |
| 聚合输出 | 4255 → 5435 | 631 → 794 |
| 新增 / 丢失输出 | 1255 / 75 | 178 / 15 |
| 预测变化样本 | 1330 | 193 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 38 → 66 | 3 → 9 |
| 概率变化样本 | 1340 | 194 |
| 最大概率差的均值 | 0.047673 | 0.048375 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.35% | 35.55% |
| 全量 Macro-F1 | 43.69% | 48.36% |

验证集：修复 153 · 退化 9 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ns_profanity_no_gender_target | 54 | 9 |
| lf_ns_political_news_no_insult | 2368 | 349 |
| lf_ns_supportive_short_conversation | 106 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e94a86af78999886ad8e8686d8fe0c3158b4b82c2e62c40da12fd38e59d69bcc | af56c74a646fd67257b51d2773a610f8754e5ca968c6546489bac362ffa9bfd0 |
| results/lf_votes.csv | 4737bc10a78d54910c99db3f44c7557c2ffc2213484658d6463bbc8820278dd8 | 61f5cb94065860bdf6b8b5efd3a64a5b4b876fae9db1bd7709f20a0f1d27de2a |
| simple_vote/weak_labels.csv | 1f5ec91f3c11ec713a1d581cf17ef342f09b3cdbf80fef88edae00f6494d0e15 | c7475dd4ba283baee8bd74ebf49b13d697b18f5cb7382a9dc733c9cd3eec2768 |

</details>
