# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2051 | 232 |
| LF 覆盖 | 1609 → 2627 | 193 → 303 |
| LF 新增 / 丢失覆盖 | 1018 / 0 | 110 / 0 |
| 聚合输出 | 1603 → 2616 | 192 → 302 |
| 新增 / 丢失输出 | 1021 / 8 | 111 / 1 |
| 预测变化样本 | 1029 | 112 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 27 | 1 → 3 |
| 概率变化样本 | 1036 | 113 |
| 最大概率差的均值 | 0.112660 | 0.111833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 60.40% |
| 全量 Macro-F1 | 69.29% | 83.76% |

验证集：修复 111 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | 407e93a175ca001dde142a6d749268ba6c592eb9ec90edefa4dcaa9180e72c9a |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 59bf4ae22128bb892fe8d8d849608256d2faa558665d6e71155d8990410cfb49 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | 26360a0e11eb92cee077b7a0b162d4c5baa2c53c93e94e33825478a32b32c8fa |

</details>
