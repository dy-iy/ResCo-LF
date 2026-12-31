# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 610 | 96 |
| LF 覆盖 | 7747 → 7946 | 956 → 992 |
| LF 新增 / 丢失覆盖 | 204 / 5 | 37 / 1 |
| 聚合输出 | 7681 → 7857 | 947 → 980 |
| 新增 / 丢失输出 | 210 / 34 | 38 / 5 |
| 预测变化样本 | 244 | 43 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 75 → 104 | 9 → 13 |
| 概率变化样本 | 244 | 43 |
| 最大概率差的均值 | 0.010603 | 0.014864 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.40% | 66.64% |
| 全量 Macro-F1 | 62.26% | 65.31% |

验证集：修复 34 · 退化 2 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spare_time_income | 24 | 8 |
| lf_lex_scam_promise_vs_concrete | 39 | 11 |
| lf_struct_concrete_duties_nonscam | 548 | 78 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ef28de816d1af4b022c642c73dafdda4fa97d47395ce95440260cf2ac298482c | 13015307914f44820b7bf5eed32456f50d9155ae5ded4a7281bc4ea397753233 |
| results/lf_votes.csv | 699df4419e3619362c862489412ca44ab5469cbc8b630435813e1410a393efe3 | 29664d63eae70282d058ef75744a72a0f8f8a729f4dfe45742a0da919b14b06b |
| simple_vote/weak_labels.csv | e3e2877c3bf5d49ccee01b162bd4c158a655abc3af5a7fe3c4e6a603f933624c | fec7058a3dd9d278f069d5ea6bb8591ba519921a885409f578fd1bb613226ab2 |

</details>
