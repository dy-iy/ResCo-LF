# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 554 | 192 |
| LF 覆盖 | 642 → 758 | 212 → 241 |
| LF 新增 / 丢失覆盖 | 122 / 6 | 35 / 6 |
| 聚合输出 | 639 → 745 | 210 → 239 |
| 新增 / 丢失输出 | 121 / 15 | 35 / 6 |
| 预测变化样本 | 149 | 44 |
| 类别翻转 | 13 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 19 | 9 → 4 |
| 概率变化样本 | 164 | 52 |
| 最大概率差的均值 | 0.067590 | 0.083712 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.26% | 76.95% |
| 全量 Macro-F1 | 78.24% | 87.12% |

验证集：修复 38 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 41 | 18 |
| lf_new_debate_no_promo | 52 | 28 |
| lf_one_lex_testimonial_ledger | 323 | 85 |
| lf_zero_lex_chat_no_pitch | 211 | 99 |
| lf_one_struct_dm_channel_handle | 13 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d32b44034477479ec636f1a630ab80742c6922633382c5a4b84155943472b4e6 | 60bc44ac49af6dc489099c08175d3474d4bee171e0512e4edf0b995ea4d00296 |
| results/lf_votes.csv | e3af2ee24abfdaf8c76911c295a769f53a5b305e5b32a01e682ab7724c9d82c7 | dd3c1929661370f5db526357e3e24a2072f5e9987152b88255d30ddd490879d3 |
| simple_vote/weak_labels.csv | 68f184e1965ccd0d1f8a06062556f564662e39506869209e16b750ccc458615c | ab1967b4fe7e8e1412ae21a9cd2ae38bef58915297c59fcfc252ceef5e74071f |

</details>
