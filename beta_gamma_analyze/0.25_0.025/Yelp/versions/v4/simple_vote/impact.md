# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 6624 | 849 |
| LF 覆盖 | 18907 → 19284 | 2434 → 2477 |
| LF 新增 / 丢失覆盖 | 878 / 501 | 113 / 70 |
| 聚合输出 | 18199 → 18517 | 2335 → 2390 |
| 新增 / 丢失输出 | 1200 / 882 | 174 / 119 |
| 预测变化样本 | 2210 | 303 |
| 类别翻转 | 128 | 10 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1783 → 1736 | 232 → 207 |
| 概率变化样本 | 2666 | 367 |
| 最大概率差的均值 | 0.036037 | 0.038382 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.13% | 56.79% |
| 全量 Macro-F1 | 65.30% | 68.79% |

验证集：修复 165 · 退化 64 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_end_lexicon | 2843 | 384 |
| lf_neg_narrative_evidence | 2074 | 263 |
| lf_neg_praise_then_pivot | 808 | 98 |
| lf_pos_value_deal | 1402 | 166 |
| lf_neg_wait_service_failure | 768 | 99 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 16b210892da4a7078814a38e4713cd4d241e191cb75eaace060575709e9a85ca | 6dd7433805634c5bfa90f3e75b0287c0fde254cfdcb3d8d1abf7a26ff953170f |
| results/lf_votes.csv | 6e8abf5882bafc9306d0177eca0eebf6c2b7df04260311e563b427271f891afb | 73fc7173cef60a043a1604a88c33cfdfe9e06b9f9cc169042f46cd4666ed5994 |
| simple_vote/weak_labels.csv | eb3e346d87f07528b086674f502752cbc1054147f480a3ebbd5c19d1f85f6241 | 101a1d6ae7f4b338ce72fb3774008bad29aae075f4660bdb69db19dea953e90d |

</details>
