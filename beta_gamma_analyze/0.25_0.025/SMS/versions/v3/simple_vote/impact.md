# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2815 | 295 |
| LF 覆盖 | 1609 → 3159 | 193 → 343 |
| LF 新增 / 丢失覆盖 | 1550 / 0 | 150 / 0 |
| 聚合输出 | 1603 → 3141 | 192 → 342 |
| 新增 / 丢失输出 | 1551 / 13 | 151 / 1 |
| 预测变化样本 | 1570 | 152 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 33 | 1 → 2 |
| 概率变化样本 | 1576 | 152 |
| 最大概率差的均值 | 0.171589 | 0.151333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 68.00% |
| 全量 Macro-F1 | 69.29% | 85.67% |

验证集：修复 150 · 退化 1 · 新增误标 1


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
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | 4a457bf3a97ece72a33faee50d1e29684fc08a5fdd11b60d4e21d74ad1018710 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | c43ffa50c14c00cd61f8e3bc2f40af3b79827d5b592a2d0c5c12bc29b319d4fe |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | 8160280c6f6b9f0abbda08063cd87f2e77a325bde0bdefdf1572066573fd10ff |

</details>
