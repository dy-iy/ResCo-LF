# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2815 | 295 |
| LF 覆盖 | 1609 → 3159 | 193 → 343 |
| LF 新增 / 丢失覆盖 | 1550 / 0 | 150 / 0 |
| 聚合输出 | 1609 → 3159 | 193 → 343 |
| 新增 / 丢失输出 | 1550 / 0 | 150 / 0 |
| 预测变化样本 | 1805 | 180 |
| 类别翻转 | 255 | 30 |
| 投票未变但聚合预测变化 | 24 | 3 |
| LF 冲突 | 15 → 33 | 1 → 2 |
| 概率变化样本 | 2934 | 318 |
| 最大概率差的均值 | 0.080619 | 0.077494 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 67.80% |
| 全量 Macro-F1 | 48.78% | 85.11% |

验证集：修复 179 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_personal_ham | 1686 | 161 |
| lf_personal_net_ham | 1444 | 148 |
| lf_promo_digit_spam | 425 | 47 |
| lf_placeholder_ham | 180 | 21 |
| lf_greeting_ham | 124 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 137cf5a30e0e7602a3fdfc6f184fa6b396e8b91c6a910bef8674e6107bbbd3d1 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | c43ffa50c14c00cd61f8e3bc2f40af3b79827d5b592a2d0c5c12bc29b319d4fe |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 40ae99dbf56ba7d58ec41023ac41f880d71a7dfbcaf2921ae8bfcb661773887c |

</details>
