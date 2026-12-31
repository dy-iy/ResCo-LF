# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 460 | 72 |
| LF 覆盖 | 3241 → 3354 | 399 → 421 |
| LF 新增 / 丢失覆盖 | 125 / 12 | 25 / 3 |
| 聚合输出 | 3241 → 3354 | 399 → 421 |
| 新增 / 丢失输出 | 125 / 12 | 25 / 3 |
| 预测变化样本 | 159 | 32 |
| 类别翻转 | 22 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 112 → 137 | 12 → 17 |
| 概率变化样本 | 2889 | 367 |
| 最大概率差的均值 | 0.015572 | 0.020877 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.11% | 33.99% |
| 全量 Macro-F1 | 46.11% | 48.23% |

验证集：修复 23 · 退化 3 · 新增误标 6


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
| Snorkel/metrics.json | 8e44803e82bb9e98e7fc481d2d7d5a79f70b63c75bdc17634552db786cf70a40 | 9611b976faf81e2693c92bdc59bc82e9b5302e98f09cac7ed78c116031d7936e |
| results/lf_votes.csv | 7cfe992546f2ab67ed401bc2cbf9eaee10422c8057e95a0ba6f0ec68d03aaf58 | ee35d4ef2b56445df552e5197b4e09b25f589d7e5ffbfc35794a92a3b77db961 |
| Snorkel/weak_labels.csv | 1e0a05d6dc35881bc12460356852f84fd82d59c3599f0a10490e11ad24c15d6a | fb9515da1e54af06ff59e3e5021b0d33bbd7f86fb04c65ee532e78424a10217d |

</details>
