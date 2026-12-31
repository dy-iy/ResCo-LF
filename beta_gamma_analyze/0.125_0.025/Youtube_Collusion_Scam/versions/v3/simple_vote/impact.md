# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 419 | 142 |
| LF 覆盖 | 556 → 671 | 183 → 232 |
| LF 新增 / 丢失覆盖 | 146 / 31 | 53 / 4 |
| 聚合输出 | 554 → 666 | 182 → 230 |
| 新增 / 丢失输出 | 145 / 33 | 53 / 5 |
| 预测变化样本 | 181 | 58 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 16 | 2 → 9 |
| 概率变化样本 | 193 | 65 |
| 最大概率差的均值 | 0.075955 | 0.099242 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 73.70% |
| 全量 Macro-F1 | 73.21% | 84.69% |

验证集：修复 51 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_crypto_market_banter | 32 | 10 |
| lf_discussion_banter_lexicon | 231 | 90 |
| lf_generic_trading_hype_chorus | 91 | 35 |
| lf_help_seeking_platform_advice_chain | 71 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | e200c3cd3915bbca6f9c53f28fb0abea592ab1a87338e914d846dea037256dc5 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | d1c82d26ff2ba34148cbad09f29cf58344c808d9f8c7fd656500d28587802c93 |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 839db1e6805d3926709a97d0763ca66e2663ea56fbb9ac97c28c8191716d28ce |

</details>
