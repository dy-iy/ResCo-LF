# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 429 | 159 |
| LF 覆盖 | 693 → 761 | 231 → 243 |
| LF 新增 / 丢失覆盖 | 89 / 21 | 18 / 6 |
| 聚合输出 | 691 → 759 | 229 → 242 |
| 新增 / 丢失输出 | 90 / 22 | 20 / 7 |
| 预测变化样本 | 112 | 27 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 8 | 5 → 4 |
| 概率变化样本 | 118 | 27 |
| 最大概率差的均值 | 0.045740 | 0.043831 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 73.05% | 77.92% |
| 全量 Macro-F1 | 84.21% | 87.57% |

验证集：修复 19 · 退化 4 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_peer_disagreement_market_thread | 148 | 66 |
| lf_struct_derision_debate_no_pitch | 134 | 47 |
| lf_lb_staking_wallet_mechanics | 96 | 60 |
| lf_lb_recovery_referral_chain | 132 | 39 |
| lf_struct_obfuscated_digits_contact | 68 | 31 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5a3b22d5d281ffac50dd8443f5fbfab4e5aa570fb13954c53eeb70407da4fd16 | 5543e7376ee73e12f73f3dbf2857242c8429981534cf8a6a9140c4c99bdae9a1 |
| results/lf_votes.csv | 628b2ceab1e5e133f4e97ace6e622c11e6290e57c1a6eb06a2c145f897be758e | 3e0cc7f682ce3030f269154bc14e0f4ea1cd95c878dd23150f355a3a94268b85 |
| simple_vote/weak_labels.csv | 57cc1b0258669fbb718e9d7256511531115f47fe342b9323696129f1a068cf5d | 80eae70b0a6352d549fcf02e646ae95c2ba9875b6fcfce7ef24de3ce4304d8be |

</details>
