# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 7687 | 936 |
| LF 覆盖 | 2044 → 7747 | 273 → 956 |
| LF 新增 / 丢失覆盖 | 5840 / 137 | 703 / 20 |
| 聚合输出 | 2044 → 7747 | 273 → 956 |
| 新增 / 丢失输出 | 5840 / 137 | 703 / 20 |
| 预测变化样本 | 5977 | 723 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 75 | 0 → 9 |
| 概率变化样本 | 7881 | 976 |
| 最大概率差的均值 | 0.023360 | 0.024846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.61% | 64.68% |
| 全量 Macro-F1 | 27.54% | 52.51% |

验证集：修复 675 · 退化 19 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_team_responsibilities | 1072 | 142 |
| lf_new_role_development_nonscam | 7477 | 899 |
| lf_new_corp_boilerplate_scam | 103 | 16 |
| lf_new_clerical_vague_scam | 25 | 9 |
| lf_new_slash_title_scam | 9 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 44760ed4928ced799b145cc98f9c361159d6e78f0637f5faf45ec42d465485c7 | f4382f78773cc5cb16fa87b011bfe5c00248293dcea9d92166514cdc9b1fe229 |
| results/lf_votes.csv | 5d50fd87babf3f3c6b5046c062cefc92ab92a3baa25d954d093df7766b2f45a9 | 699df4419e3619362c862489412ca44ab5469cbc8b630435813e1410a393efe3 |
| Snorkel/weak_labels.csv | 3f82d4c58d294eade978af4bbe7a30e740ce5cb1891460e11a41495d882d35ae | 3a2494c10c9235509d031f9526a2b165ab0962bd1316cd99d6de9909c29f7eaa |

</details>
