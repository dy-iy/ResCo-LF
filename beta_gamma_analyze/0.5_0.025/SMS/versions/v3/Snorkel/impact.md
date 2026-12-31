# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1838 | 193 |
| LF 覆盖 | 1609 → 2774 | 193 → 314 |
| LF 新增 / 丢失覆盖 | 1165 / 0 | 121 / 0 |
| 聚合输出 | 1609 → 2774 | 193 → 314 |
| 新增 / 丢失输出 | 1165 / 0 | 121 / 0 |
| 预测变化样本 | 1431 | 152 |
| 类别翻转 | 266 | 31 |
| 投票未变但聚合预测变化 | 236 | 28 |
| LF 冲突 | 15 → 17 | 1 → 1 |
| 概率变化样本 | 2544 | 289 |
| 最大概率差的均值 | 0.046427 | 0.046010 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 62.40% |
| 全量 Macro-F1 | 48.78% | 83.57% |

验证集：修复 152 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 0edfdfd297aaf879957272d5c9046c93216e4e869b2c574aec6112c295f31954 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | d00b96cbe8ce402bb8d065a6015a8f997758387e6da48fb18b6a9031c36ddcc2 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 3423f6a4dd9b53e2a9aa57c6856b0596427840dd4375a32c422a8b42689a871c |

</details>
