# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 122 | 52 |
| LF 覆盖 | 664 → 693 | 221 → 231 |
| LF 新增 / 丢失覆盖 | 29 / 0 | 10 / 0 |
| 聚合输出 | 664 → 693 | 221 → 231 |
| 新增 / 丢失输出 | 29 / 0 | 10 / 0 |
| 预测变化样本 | 32 | 11 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 1 |
| LF 冲突 | 6 → 6 | 4 → 5 |
| 概率变化样本 | 401 | 135 |
| 最大概率差的均值 | 0.018696 | 0.025713 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.81% | 73.38% |
| 全量 Macro-F1 | 81.81% | 84.31% |

验证集：修复 11 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | 8a5a8ff312ff66874b20a5b59811e4161ddc67da355284891252696a4ac69bb5 | abc9c2df061644fb1d1d8285195d843c6428fe03805f6e037f7fcbe16aa811f1 |
| results/lf_votes.csv | 6af362c60284249b2179f04f26c701ec7ef3b54476235d82805ef2ae7c59089f | 628b2ceab1e5e133f4e97ace6e622c11e6290e57c1a6eb06a2c145f897be758e |
| Snorkel/weak_labels.csv | d1fb984a7cff3f70ab7f9a905fb08c7f4697df53cfde1712bc584c8cd3959ab6 | 7355b9809ddaa497c40e46c72249fd39e4c61a4e14e9cb383fedf43f6106ffb5 |

</details>
