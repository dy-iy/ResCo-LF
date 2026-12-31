# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 460 | 171 |
| LF 覆盖 | 556 → 729 | 183 → 237 |
| LF 新增 / 丢失覆盖 | 173 / 0 | 54 / 0 |
| 聚合输出 | 556 → 729 | 183 → 237 |
| 新增 / 丢失输出 | 173 / 0 | 54 / 0 |
| 预测变化样本 | 179 | 56 |
| 类别翻转 | 6 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 22 | 2 → 9 |
| 概率变化样本 | 528 | 168 |
| 最大概率差的均值 | 0.076151 | 0.096613 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 75.00% |
| 全量 Macro-F1 | 73.46% | 85.25% |

验证集：修复 53 · 退化 1 · 新增误标 3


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
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | c83dae95631e8c84f30fe625b89d4190a828219a476ee6028a9429e9f0d02dea |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 660bdedce72ed46fbf1c51b1fafe70c8df7b8669602476d59c47ca870a032944 |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | 16a6f1e026ebf81f06204eb2bf30ed8ad322b4f6217794deac8721228a816f53 |

</details>
