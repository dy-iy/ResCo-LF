# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1487 | 158 |
| LF 覆盖 | 1609 → 2403 | 193 → 271 |
| LF 新增 / 丢失覆盖 | 794 / 0 | 78 / 0 |
| 聚合输出 | 1603 → 2390 | 192 → 270 |
| 新增 / 丢失输出 | 794 / 7 | 78 / 0 |
| 预测变化样本 | 801 | 78 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 802 | 78 |
| 最大概率差的均值 | 0.087454 | 0.078000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 53.80% |
| 全量 Macro-F1 | 69.29% | 78.76% |

验证集：修复 78 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_short_personal_note | 937 | 98 |
| lf_ham_placeholder_redacted | 172 | 19 |
| lf_ham_chat_lexicon | 471 | 48 |
| lf_ham_affection_apology | 288 | 24 |
| lf_spam_charge_notice | 115 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | a7c2495fe43522a2c78bbf49899e9b4f6dee211e44b5cfa86749b413859bb69f |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | ad5606b06f32f3c74e540fce6dff06294fe321b9cb1d6367ff6a24967446c110 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | 529caeda9c4705181bafb3d8c8404bf7c19eb542946dad35a91e472a4e0f3316 |

</details>
