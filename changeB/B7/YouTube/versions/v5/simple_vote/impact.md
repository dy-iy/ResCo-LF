# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 354 | 36 |
| LF 覆盖 | 939 → 1046 | 88 → 91 |
| LF 新增 / 丢失覆盖 | 107 / 0 | 3 / 0 |
| 聚合输出 | 935 → 1042 | 86 → 89 |
| 新增 / 丢失输出 | 109 / 2 | 3 / 0 |
| 预测变化样本 | 111 | 3 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 10 | 2 → 2 |
| 概率变化样本 | 114 | 3 |
| 最大概率差的均值 | 0.032938 | 0.012500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.83% | 73.33% |
| 全量 Macro-F1 | 82.58% | 84.23% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_apology_emoticon_reaction | 26 | 3 |
| lf_spam_tracking_url_bare_link | 123 | 2 |
| lf_ham_positive_praise_balance | 217 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 760d466b3725d1c5cb17b1fc7b030d0fa125bdf08b99b627e1b8db7330828cf4 | 67eb1c02a25105f25c01faa3cdcabc7e103072385a2d9fd434a9537eb62aef71 |
| results/lf_votes.csv | 445ff76ecd6a5cc82c5dde102ebb3e3e5c85ae795a7d2534e4cf1b36fb4a791b | f2f8777c211a52a276ff8d8bf386d661cb26d34d51dddcb1bacc7efdae2c41b2 |
| simple_vote/weak_labels.csv | 46c15b4f46e2280618f1fbac7585e7a99e18fb4426352df12a846ce571aa06e0 | c9c87d00dd8a1545d36ae454653ad863ebf0c0641e7151e98aa303308a1bf6b3 |

</details>
