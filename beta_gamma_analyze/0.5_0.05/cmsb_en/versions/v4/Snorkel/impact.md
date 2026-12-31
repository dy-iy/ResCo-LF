# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 178 | 31 |
| LF 覆盖 | 703 → 691 | 90 → 97 |
| LF 新增 / 丢失覆盖 | 63 / 75 | 17 / 10 |
| 聚合输出 | 703 → 691 | 90 → 97 |
| 新增 / 丢失输出 | 63 / 75 | 17 / 10 |
| 预测变化样本 | 285 | 45 |
| 类别翻转 | 147 | 18 |
| 投票未变但聚合预测变化 | 139 | 18 |
| LF 冲突 | 16 → 15 | 0 → 0 |
| 概率变化样本 | 694 | 98 |
| 最大概率差的均值 | 0.057539 | 0.061879 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.38% | 30.77% |
| 全量 Macro-F1 | 43.72% | 44.79% |

验证集：修复 21 · 退化 20 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 13 | 4 |
| lf_new_sexist_defensive_deflection | 128 | 18 |
| lf_new_sexist_female_ability_neg | 22 | 6 |
| lf_new_sexist_woman_role_aversion | 20 | 5 |
| lf_new_nonsexist_woman_praise | 12 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4b969e30d52c83453528d979ac2f3a634299afc1a04371092d44db6ef171c78f | 762be3ee2133e74283d4ae2244c5e2d9952dc736f0caff383de641f5f9b5538a |
| results/lf_votes.csv | 6e5b855832e8db85b8290fe52bfb6aa4a701ccb8db60195d92913930d9abb731 | d6f1268fea0fa2bd073437ce5b1bfa72fe943d4d29fc5c169935a117cdb5929e |
| Snorkel/weak_labels.csv | 9d8793cc48738ccd16682d55bcc135d2e074a0624a411cd69cda5ee89f902948 | 3d5b0c9675ff0abf4942e9f15453be5ac5e0d31be70172bd5d489f7ead802572 |

</details>
