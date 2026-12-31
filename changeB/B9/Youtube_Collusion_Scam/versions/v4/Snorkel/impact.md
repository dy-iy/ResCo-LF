# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 140 | 55 |
| LF 覆盖 | 669 → 688 | 212 → 220 |
| LF 新增 / 丢失覆盖 | 25 / 6 | 11 / 3 |
| 聚合输出 | 669 → 688 | 212 → 220 |
| 新增 / 丢失输出 | 25 / 6 | 11 / 3 |
| 预测变化样本 | 31 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 34 → 6 | 12 → 2 |
| 概率变化样本 | 345 | 116 |
| 最大概率差的均值 | 0.021244 | 0.032254 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.18% | 71.10% |
| 全量 Macro-F1 | 81.19% | 83.41% |

验证集：修复 11 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_opinion_net | 40 | 16 |
| lf_technical_market_lexicon_net | 102 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 54a2ed6be4849a0108c3998ab4fcb0773ca862f90ddbd568b776fce6b71d7dc6 | 9e4aabcfed7def6cd4483cb6136cd945e93e483e2a670535092dcf7994cdedc8 |
| results/lf_votes.csv | 45f71eac0eebc7b5ddfd930159ab1eabacf767e54e08a81e8a5dbedbf25aa033 | fa96451638ff4e55641c030bc061b0244b965923049c2f7b6fa7c04d7b0d4301 |
| Snorkel/weak_labels.csv | 8b928c4d3924a1ff79eb9bdddff055c0bedee0c9078ce1fd1deb656c49a3b3ea | 268fce9be64bcca9529ea3023a093f03321bc17fae41ffb615015c29c311ecda |

</details>
