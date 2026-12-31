# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 233 | 52 |
| LF 覆盖 | 1872 → 2060 | 276 → 313 |
| LF 新增 / 丢失覆盖 | 199 / 11 | 42 / 5 |
| 聚合输出 | 1872 → 2060 | 276 → 313 |
| 新增 / 丢失输出 | 199 / 11 | 42 / 5 |
| 预测变化样本 | 210 | 47 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 17 | 1 → 2 |
| 概率变化样本 | 2071 | 318 |
| 最大概率差的均值 | 0.001982 | 0.003109 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.60% | 12.25% |
| 全量 Macro-F1 | 13.66% | 15.25% |

验证集：修复 34 · 退化 1 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 11 | 5 |
| lf_nonsexist_dating_advice | 172 | 35 |
| lf_sexist_violence_threat_to_women | 50 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a1cc73405403946c00d921a7603bde89e5b6de45f65e8bb4bc7bcd463c2df74f | 18746b7ce2953ae4b5f1f5ba780f35120dad9fac0b9242a7f8b1b2b864d67117 |
| results/lf_votes.csv | 226b6ec104876624033ee1fd32c53896bfc24fd8795b0d81b5c3d5d2c90adfa2 | 3f70f4434abb9eb8e835298ce208c203d678c58fb56a6894b03104e1d73402d4 |
| Snorkel/weak_labels.csv | 8e8abadb2a9c16d13e7769fa01e999f725197f3ff24c12939bbbe74bc739701c | 3f2060552acf9ad9830ff44ccfb8f452a90a8dafc66324ddf6485ecbf878fcd5 |

</details>
