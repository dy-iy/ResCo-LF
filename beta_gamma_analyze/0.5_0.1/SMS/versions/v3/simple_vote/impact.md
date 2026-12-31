# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 792 | 91 |
| LF 覆盖 | 1609 → 2029 | 193 → 242 |
| LF 新增 / 丢失覆盖 | 420 / 0 | 49 / 0 |
| 聚合输出 | 1603 → 2023 | 192 → 241 |
| 新增 / 丢失输出 | 420 / 0 | 49 / 0 |
| 预测变化样本 | 420 | 49 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 15 | 1 → 1 |
| 概率变化样本 | 420 | 49 |
| 最大概率差的均值 | 0.045942 | 0.049000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 48.00% |
| 全量 Macro-F1 | 69.29% | 75.62% |

验证集：修复 49 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_placeholder_convo_ham | 172 | 20 |
| lf_firstperson_plan_ham | 416 | 41 |
| lf_apology_personal_ham | 121 | 18 |
| lf_da_know_ham | 123 | 21 |
| lf_www_billing_spam | 51 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | f725fe9e480a2e523d648b3b8cc3cfec6b380214c4e38de662eb146799f387f5 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | b7278ab9e71dcecc4e8fc1257aff35772f09b532c55c42a89ee77b2e3a29131e |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | b934f25703feb9e241935519a09e5419143bc9171fbd1405751114e6aa43ae34 |

</details>
