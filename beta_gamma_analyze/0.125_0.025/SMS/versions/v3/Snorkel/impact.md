# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2051 | 232 |
| LF 覆盖 | 1609 → 2627 | 193 → 303 |
| LF 新增 / 丢失覆盖 | 1018 / 0 | 110 / 0 |
| 聚合输出 | 1609 → 2627 | 193 → 303 |
| 新增 / 丢失输出 | 1018 / 0 | 110 / 0 |
| 预测变化样本 | 1289 | 143 |
| 类别翻转 | 271 | 33 |
| 投票未变但聚合预测变化 | 81 | 6 |
| LF 冲突 | 15 → 27 | 1 → 3 |
| 概率变化样本 | 2398 | 278 |
| 最大概率差的均值 | 0.058718 | 0.066174 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 60.20% |
| 全量 Macro-F1 | 48.78% | 82.88% |

验证集：修复 142 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_personal_chitchat_ham | 1058 | 123 |
| lf_premium_rate_spam | 307 | 40 |
| lf_short_no_promo_ham | 1024 | 113 |
| lf_greeting_wellwish_ham | 324 | 37 |
| lf_placeholder_chat_ham | 68 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 848f3143f7ebacd13110e1024df06c9a7cd1a78c80fec9d8242c0bc2e9ef5a22 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 59bf4ae22128bb892fe8d8d849608256d2faa558665d6e71155d8990410cfb49 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | c7c86bcbea486b6064f67274a54e45d2473230d0a8a220d69cdd777fab211df7 |

</details>
