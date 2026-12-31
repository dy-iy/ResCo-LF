# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 312 | 102 |
| LF 覆盖 | 890 → 950 | 265 → 275 |
| LF 新增 / 丢失覆盖 | 63 / 3 | 11 / 1 |
| 聚合输出 | 862 → 922 | 258 → 269 |
| 新增 / 丢失输出 | 75 / 15 | 14 / 3 |
| 预测变化样本 | 90 | 18 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 106 → 100 | 31 → 31 |
| 概率变化样本 | 133 | 33 |
| 最大概率差的均值 | 0.036210 | 0.032793 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.12% | 86.69% |
| 全量 Macro-F1 | 90.86% | 92.92% |

验证集：修复 14 · 退化 3 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_crypto_market_banter | 27 | 5 |
| lf_asset_cycle_macro_balance | 205 | 83 |
| lf_creator_thanks_fan_tone | 79 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 910a5b4543a26e47c331e64279ebb66ad2b7255d4da632d8c083e1357c5c711f | 2e0cc2bbd130733c121fec6424cff81c6e9dbcf5d31f589cf7ae8e19e5730839 |
| results/lf_votes.csv | 728da07cf462fec494b52f156d9fed5f243cb73392e83bb94b488ce140bbd8e6 | d3ae94834282128cef59614bb3333420527e714fef794bacd5dd6fc3b77fe70c |
| simple_vote/weak_labels.csv | 3a35023484bc3506e98c5d9dd2f0c4ec13db2b88d6d78420fc8a52fc139f12ba | 6a03063ae601f94dbb93814340e24d52c2b95c9dab39c815e45e5ec6829f9616 |

</details>
