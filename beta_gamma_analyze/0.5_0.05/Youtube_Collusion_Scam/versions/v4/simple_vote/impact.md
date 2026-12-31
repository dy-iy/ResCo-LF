# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 122 | 52 |
| LF 覆盖 | 664 → 693 | 221 → 231 |
| LF 新增 / 丢失覆盖 | 29 / 0 | 10 / 0 |
| 聚合输出 | 661 → 691 | 220 → 229 |
| 新增 / 丢失输出 | 30 / 0 | 10 / 1 |
| 预测变化样本 | 30 | 11 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 6 | 4 → 5 |
| 概率变化样本 | 32 | 11 |
| 最大概率差的均值 | 0.011850 | 0.017857 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.81% | 73.05% |
| 全量 Macro-F1 | 81.98% | 84.21% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lb_asset_tech_debate | 98 | 40 |
| lf_struct_exchange_onboarding | 28 | 10 |
| lf_lb_loss_peer_empathy | 7 | 3 |
| lf_struct_dm_help_invitation | 3 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8613ba1a92692a310b95d68e5c6a60f4b083225340af3f9d3794c6a750a880bd | 5a3b22d5d281ffac50dd8443f5fbfab4e5aa570fb13954c53eeb70407da4fd16 |
| results/lf_votes.csv | 6af362c60284249b2179f04f26c701ec7ef3b54476235d82805ef2ae7c59089f | 628b2ceab1e5e133f4e97ace6e622c11e6290e57c1a6eb06a2c145f897be758e |
| simple_vote/weak_labels.csv | 35da28650ad5ec11305aa46153c3e4493fcd4a1e6ab3b70b02710a91ecc57136 | 57cc1b0258669fbb718e9d7256511531115f47fe342b9323696129f1a068cf5d |

</details>
