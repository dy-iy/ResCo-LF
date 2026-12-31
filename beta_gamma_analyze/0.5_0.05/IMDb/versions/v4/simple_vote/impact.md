# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 9867 | 1265 |
| LF 覆盖 | 12919 → 14553 | 1630 → 1835 |
| LF 新增 / 丢失覆盖 | 1719 / 85 | 221 / 16 |
| 聚合输出 | 12504 → 14009 | 1575 → 1769 |
| 新增 / 丢失输出 | 1927 / 422 | 251 / 57 |
| 预测变化样本 | 2409 | 316 |
| 类别翻转 | 60 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 971 → 1338 | 117 → 160 |
| 概率变化样本 | 2837 | 365 |
| 最大概率差的均值 | 0.059317 | 0.062142 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.64% | 62.56% |
| 全量 Macro-F1 | 68.16% | 73.26% |

验证集：修复 202 · 退化 29 · 新增误标 57


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_pos_net_tail | 506 | 63 |
| lf_neg_disappoint_tail_balance | 4840 | 641 |
| lf_pos_craft_praise_balance | 3638 | 450 |
| lf_neg_frustration_pattern | 1350 | 176 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2022d04f7e7f35099a3bbe9637b562e1b235539461b3489f58aa661ed3624dc6 | 07ebbe8ce2a29c0e794fe1f0b4a674c8ae7e7f0ef9678628d103e8d9230af8c6 |
| results/lf_votes.csv | 4c9aca50be6e749c4e6e8d08f72debe71656c2920408ed1ef8e2c1916eb16b0e | c46be36a9d8b1c2514c3ac4a328f7bf435256de32dd13a3acbbbbfedaca3a3d5 |
| simple_vote/weak_labels.csv | 23d935663ce1b6d40aeb2b3868305f85071450b48663ab9c79d6afdbe5173e33 | f03809ae6a8d79d0341aa850bd514abf6671c945fe3963c6c2dc18348d55e9fe |

</details>
