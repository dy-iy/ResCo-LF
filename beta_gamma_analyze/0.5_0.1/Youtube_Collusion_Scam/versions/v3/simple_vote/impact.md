# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 535 | 174 |
| LF 覆盖 | 556 → 701 | 183 → 227 |
| LF 新增 / 丢失覆盖 | 157 / 12 | 46 / 2 |
| 聚合输出 | 554 → 698 | 182 → 226 |
| 新增 / 丢失输出 | 157 / 13 | 47 / 3 |
| 预测变化样本 | 173 | 50 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 8 | 2 → 2 |
| 概率变化样本 | 178 | 51 |
| 最大概率差的均值 | 0.070953 | 0.081169 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 72.40% |
| 全量 Macro-F1 | 73.21% | 84.03% |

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
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | a342193a8b6c971785daf4695ffbdcac5f9297a000659b2c9fc35c4ea9ed6952 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 6cf5058911f8a2193ca90b0c9dd54e872dcc010b0f7c6edd53c1d8431b03fe55 |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 1e1b8112c1da2764588a1b77e1157eba69c932a87d72a28076c086632e5b18ca |

</details>
