# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 792 | 91 |
| LF 覆盖 | 1609 → 2029 | 193 → 242 |
| LF 新增 / 丢失覆盖 | 420 / 0 | 49 / 0 |
| 聚合输出 | 1609 → 2029 | 193 → 242 |
| 新增 / 丢失输出 | 420 / 0 | 49 / 0 |
| 预测变化样本 | 427 | 49 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 15 | 1 → 1 |
| 概率变化样本 | 1799 | 217 |
| 最大概率差的均值 | 0.014670 | 0.015121 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 41.80% |
| 全量 Macro-F1 | 48.78% | 55.30% |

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
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 47d0852aa56a80a572aa302ddc2681b2148699956c82a2e26f21d5901b922e69 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | b7278ab9e71dcecc4e8fc1257aff35772f09b532c55c42a89ee77b2e3a29131e |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 113cefa2e0a01f4a70a1dcffc87e2a40d86f48ce58eba3384afde3e26875a9d1 |

</details>
