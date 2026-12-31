# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9429 | 1191 |
| LF 覆盖 | 13629 → 15198 | 1717 → 1896 |
| LF 新增 / 丢失覆盖 | 1569 / 0 | 179 / 0 |
| 聚合输出 | 13010 → 14468 | 1639 → 1818 |
| 新增 / 丢失输出 | 1869 / 411 | 225 / 46 |
| 预测变化样本 | 2280 | 271 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1173 → 1776 | 139 → 218 |
| 概率变化样本 | 2846 | 342 |
| 最大概率差的均值 | 0.055486 | 0.052468 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.08% | 63.16% |
| 全量 Macro-F1 | 70.16% | 73.03% |

验证集：修复 158 · 退化 31 · 新增误标 67


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_flawed_but_endorsed_balance | 6708 | 843 |
| lf_neg_expectation_gap_balance | 2344 | 305 |
| lf_neg_tail_disqualifier_verdict | 725 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 31b6578ec3a6e381cc2bb61f5dfa2776af6ec2dbd5bdc572b73a1a1f1f5c6569 | 2d4cdf6bd96b17f4b0c95b9a1d86353a3cf5c7535a97bf9d06ce7ddd1de9ec2d |
| results/lf_votes.csv | 6c2c96025cf88a5fe45e73220be0d2298c8b68134a48974d543de0aa6aa19fda | 31712a8bd99e32f2eab2d5f820176076dc288e5ff52c0f5d3a592a5e6bc1cecf |
| simple_vote/weak_labels.csv | 610d3f9f48c0be690fa959f7e75155d30d4c8e034d993885222eee30336497dc | dfb16182b997f46e1ce509f240a8519412b7d7a71aa86e5b5aa95dfd0ff87f9e |

</details>
