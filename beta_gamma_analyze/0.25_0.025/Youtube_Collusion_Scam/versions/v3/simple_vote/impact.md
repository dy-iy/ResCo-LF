# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 460 | 171 |
| LF 覆盖 | 556 → 729 | 183 → 237 |
| LF 新增 / 丢失覆盖 | 173 / 0 | 54 / 0 |
| 聚合输出 | 554 → 720 | 182 → 234 |
| 新增 / 丢失输出 | 172 / 6 | 53 / 1 |
| 预测变化样本 | 178 | 54 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 22 | 2 → 9 |
| 概率变化样本 | 189 | 57 |
| 最大概率差的均值 | 0.072465 | 0.087771 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 74.35% |
| 全量 Macro-F1 | 73.21% | 84.97% |

验证集：修复 51 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_no_collusion_channel_banter_lex | 79 | 37 |
| lf_collusion_proxy_trader_endorsement | 186 | 70 |
| lf_no_collusion_analytical_market_net | 122 | 60 |
| lf_collusion_life_change_pitch_lex | 101 | 28 |
| lf_no_collusion_conversational_multi_speaker | 92 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | 2d76810a0cec9b0dea14365643e087ec1adbf97c7d3eed5cb3e5cb05c08b0d1d |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 660bdedce72ed46fbf1c51b1fafe70c8df7b8669602476d59c47ca870a032944 |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 1a7dbedc7ae3e31d50b61231b415d804c8a51b945897fa1a95b1a52ee3c05b89 |

</details>
