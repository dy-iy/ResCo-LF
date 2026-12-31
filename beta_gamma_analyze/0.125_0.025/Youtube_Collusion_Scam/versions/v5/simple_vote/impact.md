# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 254 | 96 |
| LF 覆盖 | 712 → 772 | 240 → 256 |
| LF 新增 / 丢失覆盖 | 60 / 0 | 16 / 0 |
| 聚合输出 | 708 → 767 | 239 → 255 |
| 新增 / 丢失输出 | 60 / 1 | 16 / 0 |
| 预测变化样本 | 61 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 11 | 5 → 5 |
| 概率变化样本 | 63 | 17 |
| 最大概率差的均值 | 0.024748 | 0.026245 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.27% | 82.14% |
| 全量 Macro-F1 | 87.12% | 89.92% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_coin_technical_discussion_balance | 171 | 68 |
| lf_income_claim_guidance_balance | 69 | 24 |
| lf_obfuscated_contact_guide_chain | 23 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f3da0331fb481c59ddf65ebc907a992bb17ab2e7c3cf2462586d32bc689c3ced | a789758fb77fafe3773e1c8b32d3f868014746db4d19de80199930135a2e77d9 |
| results/lf_votes.csv | d41aa89b2fd129b4ceb259a7174b27603345e18cd3a253eb16b529dc860111aa | 18d261f77ed231209f38f30f335e9dddb1877192e339f29518001bfa3b116347 |
| simple_vote/weak_labels.csv | 634533f14c9c0ef74b8ac8dcac42a072304f5563375cd6b601f8a7c5f93b1a65 | 3a3f7e31913f574c0bbb96d3491cdc5ae1a4a086ba336810893d4b550f72edc0 |

</details>
