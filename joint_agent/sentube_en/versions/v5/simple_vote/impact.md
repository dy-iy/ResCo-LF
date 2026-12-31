# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2833 | 429 |
| LF 覆盖 | 5061 → 6318 | 698 → 878 |
| LF 新增 / 丢失覆盖 | 1257 / 0 | 180 / 0 |
| 聚合输出 | 5053 → 6304 | 698 → 877 |
| 新增 / 丢失输出 | 1257 / 6 | 180 / 1 |
| 预测变化样本 | 1263 | 181 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 62 | 2 → 3 |
| 概率变化样本 | 1282 | 181 |
| 最大概率差的均值 | 0.056101 | 0.056492 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.51% | 54.62% |
| 全量 Macro-F1 | 75.66% | 81.78% |

验证集：修复 179 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_obfuscated_domain_bait | 59 | 10 |
| lf_laughter_chat_lex | 2511 | 378 |
| lf_discount_code_offer | 10 | 4 |
| lf_timestamp_commentary | 313 | 44 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a8ee4153284643d915a814968246998fce1f22fe65ada5f397be029482fa7423 | 81e793d9e4ee2967a309bfd18030be3220499f10d6742e9b02a919c672bdc847 |
| results/lf_votes.csv | 9a4ae9b363b8aef0016d3c12ca17ed55cf75ed21680be6fb0ebcded13ade7464 | d5660b942cb50cb7cc8aa149f1bc8b1eec626eb209d46f0187e5538dbeaf41d5 |
| simple_vote/weak_labels.csv | 926039fce417294642f8920dbf4f59c5f16b9f707692f9b6d247d32ecafc064c | 1b2f360f0220fbce87833cc5ff7350742c6904ea2d30ed22658897104d2b92fb |

</details>
