# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1050 | 120 |
| LF 覆盖 | 1609 → 2209 | 193 → 261 |
| LF 新增 / 丢失覆盖 | 600 / 0 | 68 / 0 |
| 聚合输出 | 1603 → 2200 | 192 → 260 |
| 新增 / 丢失输出 | 600 / 3 | 68 / 0 |
| 预测变化样本 | 603 | 68 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 605 | 68 |
| 最大概率差的均值 | 0.066105 | 0.068000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 51.80% |
| 全量 Macro-F1 | 69.29% | 78.71% |

验证集：修复 68 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ok_got_status_ham | 448 | 57 |
| lf_spam_meta_notice | 111 | 14 |
| lf_placeholder_token_ham | 196 | 21 |
| lf_informal_code_ham | 143 | 21 |
| lf_greeting_personal_ham | 226 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | 4892d363040a17f9511a19007fb930061c40f8a3f4d0c7b26f9a9c1af04dc199 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | d0c8c9d2f6ad747fcbd362a6044b11ae5a863216c1943201a050f0f895b850b5 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | a0212d7f29493a4f0c1401cb820dff3a7664414cac61ec65a67b4a11696ea199 |

</details>
