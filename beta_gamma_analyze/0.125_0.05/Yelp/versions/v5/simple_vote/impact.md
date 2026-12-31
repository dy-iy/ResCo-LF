# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7187 | 876 |
| LF 覆盖 | 22235 → 22552 | 2856 → 2901 |
| LF 新增 / 丢失覆盖 | 791 / 474 | 93 / 48 |
| 聚合输出 | 21436 → 21781 | 2763 → 2806 |
| 新增 / 丢失输出 | 1202 / 857 | 144 / 101 |
| 预测变化样本 | 2226 | 269 |
| 类别翻转 | 167 | 24 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2114 → 2199 | 273 → 276 |
| 概率变化样本 | 3075 | 378 |
| 最大概率差的均值 | 0.039025 | 0.037589 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.87% | 66.71% |
| 全量 Macro-F1 | 72.50% | 76.03% |

验证集：修复 146 · 退化 38 · 新增误标 22


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 820 | 122 |
| lf_pos_lexicon_discourse | 1104 | 129 |
| lf_neg_recount_failure_structure | 3615 | 443 |
| lf_neg_disappointed_expectation_balance | 2640 | 315 |
| lf_neg_comparative_go_elsewhere | 965 | 110 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1f4920e308b9a78a03147253613b2cf94f4caa383a0322d588c7e6ecf3b235f3 | 2bd8ec324a76946cbf62313694240c4680ea10c74a251be748d561d52ff1ac2a |
| results/lf_votes.csv | ad12ecd7081a2809efd7356c34a8c87417ff66285168158bde5253a0701b5cf3 | 93e4f17687c27012ac05e3c45852036b895faf28e6e5b23bcc724a8ca867c151 |
| simple_vote/weak_labels.csv | 8827e1394184a53021fcd661a146a343b873ffed16493ec2c2b879435378ee61 | bf5d88fe735c91f2a92a1f438db9473bf0e2a90141f405d4ac9d7b863e7ccf97 |

</details>
