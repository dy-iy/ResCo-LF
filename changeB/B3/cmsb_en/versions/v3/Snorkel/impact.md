# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 152 | 20 |
| LF 覆盖 | 421 → 557 | 53 → 73 |
| LF 新增 / 丢失覆盖 | 136 / 0 | 20 / 0 |
| 聚合输出 | 421 → 557 | 53 → 73 |
| 新增 / 丢失输出 | 136 / 0 | 20 / 0 |
| 预测变化样本 | 137 | 20 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 8 | 0 → 0 |
| 概率变化样本 | 556 | 73 |
| 最大概率差的均值 | 0.015371 | 0.014939 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.08% | 20.77% |
| 全量 Macro-F1 | 28.65% | 31.99% |

验证集：修复 7 · 退化 0 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_mkr_banter | 117 | 15 |
| lf_new_sexist_role_denial | 31 | 3 |
| lf_new_sexist_essentialist_claim | 5 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f0579e28f109caef37a04e306ffa7b45f65c22c98293c15b710ac11a9cf26231 | fef32d8c9b047820ce4b10e902c0ad9d6a4f701249df70345d500b40c077c4b9 |
| results/lf_votes.csv | 2c8ebcd8b31cf47ca03aa11e35b08e6bcefbd7da3b0a4af4bdf1941ca7402f65 | 34de072e3e86ae948566c3bfc0c5aa0dbe529445f5e878bf18abaef3a059515e |
| Snorkel/weak_labels.csv | 4357344525edafaa79e2312e6ebfdffb423a835ead3e1fda5a74eb6d6da9deae | 0cdf80eaac27d378b37602b9620ef722c17e0b8d694e6ea02f9c319b88078e13 |

</details>
