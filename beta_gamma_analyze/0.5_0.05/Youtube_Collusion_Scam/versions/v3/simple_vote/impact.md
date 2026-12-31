# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 357 | 134 |
| LF 覆盖 | 556 → 664 | 183 → 221 |
| LF 新增 / 丢失覆盖 | 115 / 7 | 40 / 2 |
| 聚合输出 | 554 → 661 | 182 → 220 |
| 新增 / 丢失输出 | 114 / 7 | 40 / 2 |
| 预测变化样本 | 124 | 42 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 6 | 2 → 4 |
| 概率变化样本 | 128 | 45 |
| 最大概率差的均值 | 0.051513 | 0.069805 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 69.81% |
| 全量 Macro-F1 | 73.21% | 81.98% |

验证集：修复 38 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 30 | 8 |
| lf_peer_disagreement_market_thread | 165 | 70 |
| lf_lure_phrase_multi_speaker | 162 | 57 |
| lf_clickbait_channel_critique | 20 | 16 |
| lf_holder_cycle_banter | 31 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | 8613ba1a92692a310b95d68e5c6a60f4b083225340af3f9d3794c6a750a880bd |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 6af362c60284249b2179f04f26c701ec7ef3b54476235d82805ef2ae7c59089f |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 35da28650ad5ec11305aa46153c3e4493fcd4a1e6ab3b70b02710a91ecc57136 |

</details>
