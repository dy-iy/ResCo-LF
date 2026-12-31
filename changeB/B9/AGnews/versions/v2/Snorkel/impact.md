# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10581 | 1380 |
| LF 覆盖 | 30003 → 35852 | 3402 → 4170 |
| LF 新增 / 丢失覆盖 | 6236 / 387 | 850 / 82 |
| 聚合输出 | 30003 → 35852 | 3402 → 4170 |
| 新增 / 丢失输出 | 6236 / 387 | 850 / 82 |
| 预测变化样本 | 7773 | 1054 |
| 类别翻转 | 1150 | 122 |
| 投票未变但聚合预测变化 | 95 | 6 |
| LF 冲突 | 779 → 1536 | 82 → 159 |
| 概率变化样本 | 36239 | 4252 |
| 最大概率差的均值 | 0.055835 | 0.052353 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.32% | 30.62% |
| 全量 Macro-F1 | 36.94% | 45.23% |

验证集：修复 810 · 退化 54 · 新增误标 158


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 525 | 106 |
| lf_business_fx_commodities | 2889 | 369 |
| lf_world_mideast_nuclear | 2398 | 360 |
| lf_sports_cricket_terms | 451 | 135 |
| lf_business_corporate_action | 4282 | 410 |
| lf_business_reuters_ticker | 1264 | 86 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dd8488c49d5c180f0c1fbd4eb99e9276e61211c16dcac8d356df3bd95f8074df | 194e4f166df30471ed5a6619c933c31a846339b6313abf53dabf5c335fb22357 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | c969ce23f62beda297474c41bf0a75d803441b6ff65e3ac64b9e3f23aa5a0bba |
| Snorkel/weak_labels.csv | a78b18645fc4447aaaf26460a0d014189a016632215f4418b23421ff423ca49b | 2307d16ecd03efb863b061efb5d7c26a9fc631dd70cb068f53b22193f18331d4 |

</details>
