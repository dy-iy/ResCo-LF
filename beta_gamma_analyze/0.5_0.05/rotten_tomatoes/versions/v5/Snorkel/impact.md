# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 608 | 77 |
| LF 覆盖 | 3104 → 3208 | 381 → 405 |
| LF 新增 / 丢失覆盖 | 118 / 14 | 26 / 2 |
| 聚合输出 | 3104 → 3208 | 381 → 405 |
| 新增 / 丢失输出 | 118 / 14 | 26 / 2 |
| 预测变化样本 | 145 | 29 |
| 类别翻转 | 13 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 118 | 13 → 13 |
| 概率变化样本 | 2744 | 352 |
| 最大概率差的均值 | 0.017574 | 0.020650 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.95% | 32.21% |
| 全量 Macro-F1 | 43.27% | 45.77% |

验证集：修复 25 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_audience_appeal | 247 | 22 |
| lf_pos_warmth_style_balance | 236 | 42 |
| lf_neg_harsh_dismissal_pattern | 90 | 10 |
| lf_neg_explicit_bad_quality | 21 | 5 |
| lf_neg_craft_lex_balance | 51 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b1ac92dd71b895150400af162aaf863a341b0fed003cc6041b868841514faa99 | 5e29ff786e110ffc46ee0f2713f05741f89d57f681c8a1e6b53a79918771ea82 |
| results/lf_votes.csv | 32a18336a8d7b2773d0374b60c0c87f2e734e3af7a3dff1e35ce2e71597c80b6 | c19026f27bd6df887a41612814af35fd6d406b2a2a941079770aceccfcf89334 |
| Snorkel/weak_labels.csv | 1f24580b14346753fb26198593a3d942399bc4934f12c96b7f74ffb89fd202c6 | 598407ef82444c4199657716d178d83ef75ca7337971f784511f815ae846d331 |

</details>
