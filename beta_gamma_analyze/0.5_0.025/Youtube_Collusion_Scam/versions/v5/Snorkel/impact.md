# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 312 | 102 |
| LF 覆盖 | 890 → 950 | 265 → 275 |
| LF 新增 / 丢失覆盖 | 63 / 3 | 11 / 1 |
| 聚合输出 | 890 → 950 | 265 → 275 |
| 新增 / 丢失输出 | 63 / 3 | 11 / 1 |
| 预测变化样本 | 82 | 18 |
| 类别翻转 | 16 | 6 |
| 投票未变但聚合预测变化 | 2 | 2 |
| LF 冲突 | 106 → 100 | 31 → 31 |
| 概率变化样本 | 664 | 183 |
| 最大概率差的均值 | 0.044124 | 0.042849 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.09% | 87.34% |
| 全量 Macro-F1 | 90.87% | 92.64% |

验证集：修复 14 · 退化 4 · 新增误标 3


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
| Snorkel/metrics.json | 51654f93b4db3422e8e7a6bb04627c3b6c82957e92a1d01d2d21693a6f6bac44 | 660311eafc09fc461cd831ef7037de943a00dfcc015b4114779d78660baed2d8 |
| results/lf_votes.csv | 728da07cf462fec494b52f156d9fed5f243cb73392e83bb94b488ce140bbd8e6 | d3ae94834282128cef59614bb3333420527e714fef794bacd5dd6fc3b77fe70c |
| Snorkel/weak_labels.csv | 69117135aa3ba1958c00b8ce2700a2879cbee2d2a27bc7052dd382fcd4d91ad4 | 76df6d92e17fda1180e372ad41f4b0c78c3542cb6d312feb696319a742f4f8a3 |

</details>
