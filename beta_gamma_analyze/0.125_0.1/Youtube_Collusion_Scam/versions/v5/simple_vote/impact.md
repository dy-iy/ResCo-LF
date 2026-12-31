# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 339 | 116 |
| LF 覆盖 | 758 → 776 | 241 → 244 |
| LF 新增 / 丢失覆盖 | 20 / 2 | 3 / 0 |
| 聚合输出 | 745 → 769 | 239 → 243 |
| 新增 / 丢失输出 | 26 / 2 | 4 / 0 |
| 预测变化样本 | 28 | 5 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 19 → 16 | 4 → 4 |
| 概率变化样本 | 31 | 5 |
| 最大概率差的均值 | 0.010471 | 0.008658 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.95% | 78.57% |
| 全量 Macro-F1 | 87.12% | 88.28% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 15 | 5 |
| lf_one_platform_help_chain | 248 | 91 |
| lf_zero_price_cycle_banter | 83 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 60bc44ac49af6dc489099c08175d3474d4bee171e0512e4edf0b995ea4d00296 | cb39fe0b946e4f14287331ab1ae2aae50a6049e3c48ffef5817fc72147e5f80d |
| results/lf_votes.csv | dd3c1929661370f5db526357e3e24a2072f5e9987152b88255d30ddd490879d3 | a9e8269fe060d2121643924f0ff1268c1b957f07ef7783573fea5c1334e38b94 |
| simple_vote/weak_labels.csv | ab1967b4fe7e8e1412ae21a9cd2ae38bef58915297c59fcfc252ceef5e74071f | e6b9a49851cde5eb3544f4228fe2c0bcc282f05f43ec33e25cbd373fa01be797 |

</details>
