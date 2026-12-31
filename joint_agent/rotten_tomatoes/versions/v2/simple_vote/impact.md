# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2652 | 344 |
| LF 覆盖 | 717 → 2710 | 78 → 347 |
| LF 新增 / 丢失覆盖 | 1994 / 1 | 271 / 2 |
| 聚合输出 | 709 → 2686 | 78 → 345 |
| 新增 / 丢失输出 | 1988 / 11 | 271 / 4 |
| 预测变化样本 | 2001 | 276 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 35 | 0 → 4 |
| 概率变化样本 | 2007 | 277 |
| 最大概率差的均值 | 0.117523 | 0.130047 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.82% | 25.63% |
| 全量 Macro-F1 | 10.85% | 37.71% |

验证集：修复 212 · 退化 1 · 新增误标 60


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_critical_pan | 34 | 4 |
| lf_positive_lexicon_balance | 1910 | 247 |
| lf_negative_lexicon_balance | 693 | 83 |
| lf_negative_too_more_contrast | 50 | 9 |
| lf_negative_execution_failure | 109 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 28f19297a17e90b87b6f67a4243977d63f3f3f0f7c29e880e607fccfb47c562b | 0d967d51fb3dccb723f16457c1ca34d68eac572b698fc6410bf195d6d85c443c |
| results/lf_votes.csv | b4a1a8ed7be25a660818774da8ceffb544deaca7e0d82b69ffa73bf20d24eb3d | a7a0df3c4571345b11db5b68823ba42987f38172e715ca64464b62c67319a2aa |
| simple_vote/weak_labels.csv | bff0e27506a3b336e92e68427d29e74afea879853cc33b788068daa957653e50 | e60bb445afc772cad621ddce3e8c645790a6710a4e7c55c6fb6944f911070ada |

</details>
