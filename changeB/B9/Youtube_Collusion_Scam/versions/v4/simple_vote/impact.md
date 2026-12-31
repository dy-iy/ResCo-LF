# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 140 | 55 |
| LF 覆盖 | 669 → 688 | 212 → 220 |
| LF 新增 / 丢失覆盖 | 25 / 6 | 11 / 3 |
| 聚合输出 | 656 → 687 | 207 → 218 |
| 新增 / 丢失输出 | 37 / 6 | 15 / 4 |
| 预测变化样本 | 43 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 34 → 6 | 12 → 2 |
| 概率变化样本 | 63 | 26 |
| 最大概率差的均值 | 0.020615 | 0.036255 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.56% | 70.45% |
| 全量 Macro-F1 | 80.08% | 82.97% |

验证集：修复 15 · 退化 3 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_opinion_net | 40 | 16 |
| lf_technical_market_lexicon_net | 102 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6408f2984e4af4a6b485716b86975e9f2c232285ebcb409d222d800c8446a1d3 | 0c12cbea1055d395d760df9ccfd44b2117f35bc60ffcdbbfdad6aad480f7aefa |
| results/lf_votes.csv | 45f71eac0eebc7b5ddfd930159ab1eabacf767e54e08a81e8a5dbedbf25aa033 | fa96451638ff4e55641c030bc061b0244b965923049c2f7b6fa7c04d7b0d4301 |
| simple_vote/weak_labels.csv | 68e6a50b3270cfd2bac722f2b361b29bf2986881060ca6de029b5411ad054197 | d7dc754329cadd4fb6ded9b95e8bdfe165891fb6d9b4b4f8c65ff8a27c73d11d |

</details>
