# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1838 | 193 |
| LF 覆盖 | 1609 → 2774 | 193 → 314 |
| LF 新增 / 丢失覆盖 | 1165 / 0 | 121 / 0 |
| 聚合输出 | 1603 → 2767 | 192 → 313 |
| 新增 / 丢失输出 | 1166 / 2 | 121 / 0 |
| 预测变化样本 | 1168 | 121 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 17 | 1 → 1 |
| 概率变化样本 | 1168 | 121 |
| 最大概率差的均值 | 0.127707 | 0.121000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 62.40% |
| 全量 Macro-F1 | 69.29% | 83.62% |

验证集：修复 121 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_low_signal_ham | 1020 | 105 |
| lf_billing_ringtone_spam | 121 | 12 |
| lf_entity_placeholder_ham | 194 | 21 |
| lf_personal_chit_ham | 722 | 73 |
| lf_greeting_goodwill_ham | 215 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | 4d00af8e311eb514c12e24fea193934297336f6c9f318d7d362401a58ac3cb3d |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | d00b96cbe8ce402bb8d065a6015a8f997758387e6da48fb18b6a9031c36ddcc2 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | c4ea38fce1a79eb083d5c8fc26157fb320e5b3ef6c2c31ff658935f1a9c4aaad |

</details>
