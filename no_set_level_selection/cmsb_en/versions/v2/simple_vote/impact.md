# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 502 | 65 |
| LF 覆盖 | 127 → 578 | 14 → 75 |
| LF 新增 / 丢失覆盖 | 451 / 0 | 61 / 0 |
| 聚合输出 | 127 → 566 | 14 → 74 |
| 新增 / 丢失输出 | 442 / 3 | 60 / 0 |
| 预测变化样本 | 445 | 60 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 13 | 0 → 1 |
| 概率变化样本 | 446 | 60 |
| 最大概率差的均值 | 0.122234 | 0.115385 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 24.23% |
| 全量 Macro-F1 | 8.14% | 37.20% |

验证集：修复 52 · 退化 0 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_url_report | 229 | 27 |
| lf_sexist_dislike_female_role | 117 | 20 |
| lf_nonsexist_womensday_tag | 188 | 24 |
| lf_nonsexist_woman_appreciation | 70 | 10 |
| lf_sexist_generalized_inability | 25 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5e08f58c7661ac84c8809aa7800d0e49bd87913991daaf8bab644445e17f8724 | 4fd0ea28879bd78971ead96cd9a352a9dbcbcd61f2a482358ea5758707ab9234 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 33142bec8b30af3474c6eab56842bf31efbad7bb9f083470cd06448af353a5d8 |
| simple_vote/weak_labels.csv | 2432f0b39029e2afc4f8ddc5d7c6eea6781b85d2b5465a136481caeedc8f0f27 | 159647dc73f4f3d114a89b7dd5c07a0cafb3fae003dbeb28eb41a22c6c5f3118 |

</details>
