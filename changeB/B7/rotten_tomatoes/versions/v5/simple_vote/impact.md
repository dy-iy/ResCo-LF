# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 460 | 72 |
| LF 覆盖 | 3241 → 3354 | 399 → 421 |
| LF 新增 / 丢失覆盖 | 125 / 12 | 25 / 3 |
| 聚合输出 | 3169 → 3277 | 390 → 407 |
| 新增 / 丢失输出 | 135 / 27 | 24 / 7 |
| 预测变化样本 | 165 | 32 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 112 → 137 | 12 → 17 |
| 概率变化样本 | 183 | 33 |
| 最大概率差的均值 | 0.009817 | 0.015634 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.55% | 33.24% |
| 全量 Macro-F1 | 45.46% | 47.48% |

验证集：修复 22 · 退化 4 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 20 | 7 |
| lf_pos_craft_story_balance | 247 | 33 |
| lf_neg_faint_praise_balance | 17 | 6 |
| lf_pos_concession_works_pattern | 44 | 7 |
| lf_neg_thin_runtime_balance | 60 | 10 |
| lf_neg_dismissive_pattern | 112 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3465948fd4fa69d72958994f1647b6eeddcf2e99c19dfb79c69c0cdccf4ea0fc | e89e70245c7a70223a52fa09a9389e90abc36b78de5d2dae4e754026d7df87be |
| results/lf_votes.csv | 7cfe992546f2ab67ed401bc2cbf9eaee10422c8057e95a0ba6f0ec68d03aaf58 | ee35d4ef2b56445df552e5197b4e09b25f589d7e5ffbfc35794a92a3b77db961 |
| simple_vote/weak_labels.csv | a15514488c99cd1fa4d69bce0ef097ae80b775aacfb35e62b87c73e09730eaee | 0f29fffde87f24bd82fb148803a659df772bdc66661a47c0841796757b98d846 |

</details>
