# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 668 | 83 |
| LF 覆盖 | 127 → 744 | 14 → 93 |
| LF 新增 / 丢失覆盖 | 617 / 0 | 79 / 0 |
| 聚合输出 | 127 → 740 | 14 → 93 |
| 新增 / 丢失输出 | 616 / 3 | 79 / 0 |
| 预测变化样本 | 619 | 79 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 4 | 0 → 0 |
| 概率变化样本 | 619 | 79 |
| 最大概率差的均值 | 0.169775 | 0.151923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 30.77% |
| 全量 Macro-F1 | 8.14% | 41.17% |

验证集：修复 69 · 退化 0 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_url_context | 341 | 39 |
| lf_nonsexist_women_positive | 271 | 35 |
| lf_nonsexist_tv_banter | 117 | 15 |
| lf_sexist_group_negative | 54 | 6 |
| lf_sexist_role_stereotype | 9 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5e08f58c7661ac84c8809aa7800d0e49bd87913991daaf8bab644445e17f8724 | 03f50545d9a72bef85de895826ea853442d5fcbfee2e30c97067ce4ff8c2a2be |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 5a60ad33739446cabb08da8e4b8a6d62a1a3a3c743264f508cecd62f077c0cb2 |
| simple_vote/weak_labels.csv | 2432f0b39029e2afc4f8ddc5d7c6eea6781b85d2b5465a136481caeedc8f0f27 | 1b2ba2050a14d018a22d02d075f50b92d534664a58a22cb3fa0c5c4e4cdaff21 |

</details>
