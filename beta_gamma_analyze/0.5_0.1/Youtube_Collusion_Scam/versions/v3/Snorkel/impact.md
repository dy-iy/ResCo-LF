# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 535 | 174 |
| LF 覆盖 | 556 → 701 | 183 → 227 |
| LF 新增 / 丢失覆盖 | 157 / 12 | 46 / 2 |
| 聚合输出 | 556 → 701 | 183 → 227 |
| 新增 / 丢失输出 | 157 / 12 | 46 / 2 |
| 预测变化样本 | 177 | 49 |
| 类别翻转 | 8 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 8 | 2 → 2 |
| 概率变化样本 | 511 | 161 |
| 最大概率差的均值 | 0.078051 | 0.088194 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 72.73% |
| 全量 Macro-F1 | 73.46% | 84.24% |

验证集：修复 46 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 41 | 11 |
| lf_mentor_profit_pitch_one | 226 | 80 |
| lf_mech_discussion_no_promo_zero | 172 | 60 |
| lf_banter_laugh_thread_zero | 39 | 24 |
| lf_third_party_expert_praise_chain | 225 | 68 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | 2d2bae39fc40ec13b57edb6134175fa11c4b66b504827b8cff52232e6cb7cad6 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 6cf5058911f8a2193ca90b0c9dd54e872dcc010b0f7c6edd53c1d8431b03fe55 |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | 68f6b98d4e487b89428cd4adf3f2b494b46927ec5c2733dd8790581ffa1f20d1 |

</details>
