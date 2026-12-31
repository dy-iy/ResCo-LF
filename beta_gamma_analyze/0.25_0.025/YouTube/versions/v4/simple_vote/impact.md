# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 478 | 60 |
| LF 覆盖 | 877 → 1054 | 82 → 100 |
| LF 新增 / 丢失覆盖 | 177 / 0 | 18 / 0 |
| 聚合输出 | 855 → 1037 | 81 → 100 |
| 新增 / 丢失输出 | 185 / 3 | 19 / 0 |
| 预测变化样本 | 188 | 19 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 23 → 26 | 1 → 1 |
| 概率变化样本 | 188 | 19 |
| 最大概率差的均值 | 0.054172 | 0.076389 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.67% | 82.50% |
| 全量 Macro-F1 | 79.37% | 89.58% |

验证集：修复 19 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_name_praise_ham | 334 | 44 |
| lf_spaced_domain_promo_spam | 20 | 6 |
| lf_subscribe_imperative_spam | 106 | 7 |
| lf_reflective_contrast_ham | 20 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 737b5335bb62e3cb02d8a91a7109c9e0ca503aad8aac45696e9103f1aeffa428 | cd491631648885828e633f6f23e677979945284f9dbba514fba33677a7548196 |
| results/lf_votes.csv | a2ad520d535e5dc421222c610d7684507819d2ae48f5c9d6c2d07b321fe8bcd2 | 461b9696a528fd08488479047cca0fa3991be22a08c4c97901fe4f70b3b15baa |
| simple_vote/weak_labels.csv | 62bc87b08c24de97c8d4e3aa33f1b1c4b808ed38680a2987a310f7102f3997fe | a01e0e9a5e2727dbbdc4fdb1dbb07d44533ab5205989a19070c64e99f8211e2a |

</details>
