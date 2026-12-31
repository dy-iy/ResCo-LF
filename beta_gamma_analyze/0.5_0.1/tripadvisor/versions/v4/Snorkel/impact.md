# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2014 | 302 |
| LF 覆盖 | 10818 → 10927 | 1584 → 1587 |
| LF 新增 / 丢失覆盖 | 319 / 210 | 40 / 37 |
| 聚合输出 | 10818 → 10927 | 1584 → 1587 |
| 新增 / 丢失输出 | 319 / 210 | 40 / 37 |
| 预测变化样本 | 693 | 97 |
| 类别翻转 | 164 | 20 |
| 投票未变但聚合预测变化 | 24 | 3 |
| LF 冲突 | 661 → 957 | 98 → 150 |
| 概率变化样本 | 8149 | 1201 |
| 最大概率差的均值 | 0.027834 | 0.026546 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.80% | 81.31% |
| 全量 Macro-F1 | 81.77% | 82.25% |

验证集：修复 34 · 退化 43 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 607 | 93 |
| lf_neg_staff_attitude_lex | 1054 | 149 |
| lf_neg_theft_pattern | 165 | 20 |
| lf_neg_overall_lexnet | 520 | 86 |
| lf_neg_contrast_tail_net | 138 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2c29d8fd17368dae4aa0d75ee6ec25e91e4250dc049e319a096d3a540bcc6bba | 7ce988172a2a5aaa866e794d8cadf6365f6142537b4f81ec6a554235efead3b6 |
| results/lf_votes.csv | 670618dc63c31f9e3a35cd01fa48267b1b20237b46e1b4a253a73599897943f5 | 40935d0e026d9954001b9153a1dfae4f8477796ebaa5f68de702edb85ccbeb01 |
| Snorkel/weak_labels.csv | 0082ca26513ae623da8f7a9fc48ad3449dd04538c8dfa4b941adf47dcab7fb53 | 4bf5081c62c1793704c4664ffac950b2478bfb61d53eadc4243445326670540c |

</details>
