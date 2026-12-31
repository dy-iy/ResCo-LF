# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 281 | 109 |
| LF 覆盖 | 556 → 618 | 183 → 209 |
| LF 新增 / 丢失覆盖 | 65 / 3 | 27 / 1 |
| 聚合输出 | 554 → 614 | 183 → 209 |
| 新增 / 丢失输出 | 67 / 7 | 27 / 1 |
| 预测变化样本 | 74 | 28 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 7 | 1 → 1 |
| 概率变化样本 | 75 | 28 |
| 最大概率差的均值 | 0.029021 | 0.045455 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 66.88% |
| 全量 Macro-F1 | 73.46% | 80.16% |

验证集：修复 27 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 5 | 1 |
| lf_promo_expert_lexicon_one | 144 | 57 |
| lf_market_analysis_no_pitch_zero | 94 | 35 |
| lf_dm_guaranteed_service_pitch | 10 | 8 |
| lf_community_banter_no_pitch_zero | 49 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0227bfb5a5eb0d0c6c4042f3804933194e1a15ac928735630fd1e0c37488d49c | c75e6aea124fb3a2a5a0f115c2ddf45ff852723b4f9dbf3edb077136abecc30e |
| results/lf_votes.csv | 970f663db5e08c24233a92e95187f8dbf4726e9db30cc5d14070edb531537a7a | 3666348d4140a5bb329ff93a2a3b07553291853283ce4198d8cdf55767016bc0 |
| simple_vote/weak_labels.csv | 508a9a1132efbec5bd06d4b5be3012699c9d954ae60b37604590a4396eb86cac | 699d06b418b774b25596ee3c4a6f58fd17c5617ca2dfb9b4cbc63219912c6e2c |

</details>
