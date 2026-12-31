# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2256 | 283 |
| LF 覆盖 | 4318 → 4879 | 539 → 614 |
| LF 新增 / 丢失覆盖 | 561 / 0 | 75 / 0 |
| 聚合输出 | 4318 → 4879 | 539 → 614 |
| 新增 / 丢失输出 | 561 / 0 | 75 / 0 |
| 预测变化样本 | 619 | 81 |
| 类别翻转 | 58 | 6 |
| 投票未变但聚合预测变化 | 3 | 1 |
| LF 冲突 | 278 → 432 | 33 → 55 |
| 概率变化样本 | 3330 | 435 |
| 最大概率差的均值 | 0.044034 | 0.045691 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.62% | 45.26% |
| 全量 Macro-F1 | 51.03% | 55.97% |

验证集：修复 61 · 退化 1 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_craft_failure_balance | 656 | 89 |
| lf_pos_ambition_vision_balance | 1332 | 158 |
| lf_neg_negated_praise_pattern | 179 | 21 |
| lf_pos_concessive_resolution | 89 | 15 |
| lf_neg_derivative_rehash_pattern | 99 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 742748126dfb0a415abef66236188657184c5c89b108b985cd936a0647991519 | 1a7aa603276d20fb3b164710a24bc0924e1ad9985442ce2f855ad01e02722435 |
| results/lf_votes.csv | 28e5f661bd49969d2ae2fb75fe3656a5081a7f342b1f07097743733a54250a02 | a713aabddb579504a36ee599b07fbc674dedd338c4cf103e55531e869d75d9a5 |
| Snorkel/weak_labels.csv | 50f3ec5bd9696c18a69afd73ab24f8c4e9f427450cfb981f7df7feb8aee311d0 | 1faeda7980300512479659ed88b780a4b4c0fa3da406390aae9f172e6d75731e |

</details>
