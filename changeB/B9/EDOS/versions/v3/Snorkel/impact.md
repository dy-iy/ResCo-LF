# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 433 | 78 |
| LF 覆盖 | 1692 → 1925 | 259 → 296 |
| LF 新增 / 丢失覆盖 | 303 / 70 | 56 / 19 |
| 聚合输出 | 1692 → 1925 | 259 → 296 |
| 新增 / 丢失输出 | 303 / 70 | 56 / 19 |
| 预测变化样本 | 396 | 75 |
| 类别翻转 | 23 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 1 → 1 |
| 概率变化样本 | 1988 | 314 |
| 最大概率差的均值 | 0.005142 | 0.006667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 11.40% |
| 全量 Macro-F1 | 12.05% | 13.37% |

验证集：修复 39 · 退化 11 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 55 | 17 |
| lf_not_sexist_citation_context | 31 | 7 |
| lf_sexist_desire_stereotype | 12 | 5 |
| lf_sexist_women_negative_claims | 52 | 9 |
| lf_not_sexist_advice_no_insult | 285 | 42 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 567e4dffe4ec46dc04bd9845233f5c5995659d57e0304332f892e3605012b5a5 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | b0652b5d5d0d39f6b370436b5ce2b96b607c7dc9aea42f4d50ed7da421523267 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | b6e287705ac79e952f7a2187c9692e226dbba8dcd05036485081150ee36f3a5c |

</details>
