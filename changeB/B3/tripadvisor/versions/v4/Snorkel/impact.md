# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1313 | 180 |
| LF 覆盖 | 10386 → 10685 | 1525 → 1560 |
| LF 新增 / 丢失覆盖 | 299 / 0 | 35 / 0 |
| 聚合输出 | 10386 → 10685 | 1525 → 1560 |
| 新增 / 丢失输出 | 299 / 0 | 35 / 0 |
| 预测变化样本 | 356 | 43 |
| 类别翻转 | 57 | 8 |
| 投票未变但聚合预测变化 | 31 | 2 |
| LF 冲突 | 300 → 654 | 36 → 80 |
| 概率变化样本 | 6148 | 912 |
| 最大概率差的均值 | 0.021113 | 0.018570 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.73% | 81.20% |
| 全量 Macro-F1 | 78.91% | 81.67% |

验证集：修复 30 · 退化 3 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_service_misconduct | 798 | 122 |
| lf_neg_room_facility_lexicon | 609 | 83 |
| lf_neg_contrast_leadin_tail | 49 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c83529f64f355bf21d3422b7ccf23f9c7ee89f18eebd180753e54f56c4acc9ad | 7038c22fbe278f9fc57cd7cb3e1f685c4640fc9c70996480c0de9429e3cef74a |
| results/lf_votes.csv | 05284f2a7ceae7b33e336308e34c44289c4b5b238e2ba984a9fcc8e045e49fd6 | 61b796da8de30a05ed407db1d8dda27376ff79b3de89d69302d7d0ab296504ea |
| Snorkel/weak_labels.csv | f7cf8ad8dc4c6af42c300512a5b64f853c92e2475e674f5b7147238113b44e47 | f61254b41c1b5209dc9204ba8aa41aea0287dddb89ec61af71ce845856c192d6 |

</details>
