# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1602 | 232 |
| LF 覆盖 | 4988 → 5783 | 732 → 859 |
| LF 新增 / 丢失覆盖 | 795 / 0 | 127 / 0 |
| 聚合输出 | 4831 → 5583 | 710 → 832 |
| 新增 / 丢失输出 | 827 / 75 | 131 / 9 |
| 预测变化样本 | 918 | 140 |
| 类别翻转 | 16 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 196 → 304 | 29 → 37 |
| 概率变化样本 | 945 | 142 |
| 最大概率差的均值 | 0.050159 | 0.053775 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.35% | 40.53% |
| 全量 Macro-F1 | 50.14% | 56.47% |

验证集：修复 118 · 退化 3 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_workplace_lex | 761 | 109 |
| lf_world_global_affairs_lex | 298 | 52 |
| lf_scitech_discovery_ancient | 484 | 59 |
| lf_biz_career_advice_struct | 139 | 23 |
| lf_biz_marketing_customers | 134 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0f74cb0e87994723098ab95ef6434648020124a764b3306a64d4c1fbb7a9bc01 | ad4b644ce721aa141cf7879f724850b6bab301da5e179f398e245d752f9c4e62 |
| results/lf_votes.csv | 9841dd529b841d38980a508ca9fc9adc7ab9df96ff4d670b631cd6317576cc9b | 4e5fe9e3d7888f27ac5b679bfb4d7f88ff36e54d510a9e181fff2743e490a591 |
| simple_vote/weak_labels.csv | 00df35f83344a8c2edcc1934e7e415399ac8538ce3625c46a1303e85408c2dfa | 54c74e5f0e066de12673ffabfab272e86731303a29c31a949a6770aba31ce8b6 |

</details>
