# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 497 | 136 |
| LF 覆盖 | 551 → 785 | 176 → 229 |
| LF 新增 / 丢失覆盖 | 234 / 0 | 53 / 0 |
| 聚合输出 | 550 → 776 | 174 → 227 |
| 新增 / 丢失输出 | 232 / 6 | 53 / 0 |
| 预测变化样本 | 238 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 14 | 2 → 3 |
| 概率变化样本 | 241 | 54 |
| 最大概率差的均值 | 0.095276 | 0.087121 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.19% | 71.10% |
| 全量 Macro-F1 | 71.07% | 82.39% |

验证集：修复 49 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_peer_dialogue_no_promo_structural | 276 | 73 |
| lf_trading_mentor_promo_balance | 224 | 61 |
| lf_value_debate_media_critique_lexicon | 14 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 698a42058510223d8b16cd71353e32259ebc6586d22b369b149f21b84f66e349 | 8b0263134d8d2843366addfe16c1908e92f10237b0a29a43cd16d3dd5335b960 |
| results/lf_votes.csv | 054b425822b11bccb868744883d892195fd93040e3b0a1f1f7c9efbe9f619e6d | b215f016bcb07896f26d102478acb8dd94a6da36d4eab074729b591164261731 |
| simple_vote/weak_labels.csv | 4f0ba0b48a1baad2ec82ae76b428c096b7c92943b6d75823477c5281503a1c1b | b7f6f622ef2899cd844c6d2c14faae48f149a84c2575590f75b512b4b921ac39 |

</details>
