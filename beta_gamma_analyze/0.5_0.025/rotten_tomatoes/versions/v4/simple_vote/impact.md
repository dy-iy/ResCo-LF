# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2803 | 338 |
| LF 覆盖 | 3413 → 4318 | 424 → 539 |
| LF 新增 / 丢失覆盖 | 905 / 0 | 115 / 0 |
| 聚合输出 | 3328 → 4201 | 414 → 527 |
| 新增 / 丢失输出 | 938 / 65 | 118 / 5 |
| 预测变化样本 | 1004 | 123 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 147 → 278 | 18 → 33 |
| 概率变化样本 | 1090 | 137 |
| 最大概率差的均值 | 0.058953 | 0.058873 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.27% | 39.34% |
| 全量 Macro-F1 | 43.41% | 51.06% |

验证集：修复 89 · 退化 3 · 新增误标 29


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_accessible_fun_balance | 1232 | 154 |
| lf_neg_execution_balance | 762 | 92 |
| lf_neg_faint_praise | 162 | 18 |
| lf_pos_craft_uplift_balance | 905 | 107 |
| lf_neg_overlong_runtime | 41 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c177df55d0076e8073f9ea3aff0fd7a361d1bb73db1bf8d9bef93f9fca7d8a4d | 4ea124bb4ddf4253e3a7f461edc28bf47b68241d2c0fa4f8c2b6c55c365692a0 |
| results/lf_votes.csv | 6e0b5d9f4097f3654553a1d18dc3cf8dcbbf786b0567261ba1c67608527fd024 | 28e5f661bd49969d2ae2fb75fe3656a5081a7f342b1f07097743733a54250a02 |
| simple_vote/weak_labels.csv | e16b0497c91247b355ec841ba2c1e59595abd1ae545c35d6589d9e9a54df2b8b | 455dbfa09163ec7b3f2689fcc3c4819cdfc0ce32c11327f334679ba502834816 |

</details>
