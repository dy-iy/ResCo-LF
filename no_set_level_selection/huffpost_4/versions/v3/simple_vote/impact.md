# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1869 | 280 |
| LF 覆盖 | 3742 → 4988 | 551 → 732 |
| LF 新增 / 丢失覆盖 | 1246 / 0 | 181 / 0 |
| 聚合输出 | 3687 → 4831 | 545 → 710 |
| 新增 / 丢失输出 | 1232 / 88 | 179 / 14 |
| 预测变化样本 | 1320 | 193 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 61 → 196 | 7 → 29 |
| 概率变化样本 | 1369 | 201 |
| 最大概率差的均值 | 0.074604 | 0.076445 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.27% | 34.35% |
| 全量 Macro-F1 | 41.74% | 50.14% |

验证集：修复 137 · 退化 5 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_internet_platforms | 881 | 124 |
| lf_world_governance_elections | 435 | 70 |
| lf_scitech_bio_health | 155 | 20 |
| lf_business_labor_wages | 202 | 40 |
| lf_business_profile_smallbiz | 246 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d6b6a088b02e9a389fe81fa32a14a94aaa05fb3ead16d02a7e505bca2ffd0e47 | 0f74cb0e87994723098ab95ef6434648020124a764b3306a64d4c1fbb7a9bc01 |
| results/lf_votes.csv | 71f907adf22b403482d733e6dc9d5635e13feccabdc8a1a96c2c144a3acf9770 | 9841dd529b841d38980a508ca9fc9adc7ab9df96ff4d670b631cd6317576cc9b |
| simple_vote/weak_labels.csv | 76db5363e48227a0800edf4f9ca23b21e2512c24cbaec9838fed63db8aaeaf69 | 00df35f83344a8c2edcc1934e7e415399ac8538ce3625c46a1303e85408c2dfa |

</details>
