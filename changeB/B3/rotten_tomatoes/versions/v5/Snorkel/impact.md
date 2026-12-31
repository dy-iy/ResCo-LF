# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1241 | 154 |
| LF 覆盖 | 3017 → 3455 | 358 → 420 |
| LF 新增 / 丢失覆盖 | 438 / 0 | 62 / 0 |
| 聚合输出 | 3017 → 3455 | 358 → 420 |
| 新增 / 丢失输出 | 438 / 0 | 62 / 0 |
| 预测变化样本 | 472 | 64 |
| 类别翻转 | 34 | 2 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 65 → 120 | 6 → 12 |
| 概率变化样本 | 2381 | 304 |
| 最大概率差的均值 | 0.029920 | 0.032161 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.67% | 31.08% |
| 全量 Macro-F1 | 38.70% | 42.76% |

验证集：修复 48 · 退化 1 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_affect_entertainment_lex | 940 | 119 |
| lf_neg_underwhelm_lex_balance | 227 | 28 |
| lf_pos_concessive_uplift | 151 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6ef2a88cef8ef2950606a243b9f93b0f667c969254873ab510ceb118a2ebc8dd | 2c3170cb60328e83de5fd04451f7752cef936efa994728fc433915da7671bbd6 |
| results/lf_votes.csv | ff709c9aa5cc0ace46d2567bd8840df5590bd016eb34e2db252a7c07f7532b3f | f98834b386a402bdee244bb1d10b31d1aed3cb5b3e859c2c4ef138d94618647c |
| Snorkel/weak_labels.csv | 00ed06014468da5dde55c29ef3cffdab7596fe68c006514378df1d378dbcbd33 | 9523329cdcaf5238ecd0dea21d4101197f35765112d55f52f2df03d1db8fe26d |

</details>
