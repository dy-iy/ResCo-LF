# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2379 | 364 |
| LF 覆盖 | 6868 → 7825 | 1005 → 1140 |
| LF 新增 / 丢失覆盖 | 957 / 0 | 135 / 0 |
| 聚合输出 | 6845 → 7800 | 1004 → 1139 |
| 新增 / 丢失输出 | 959 / 4 | 135 / 0 |
| 预测变化样本 | 963 | 135 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 36 → 41 | 2 → 4 |
| 概率变化样本 | 964 | 137 |
| 最大概率差的均值 | 0.042517 | 0.042551 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.67% | 71.10% |
| 全量 Macro-F1 | 84.12% | 87.22% |

验证集：修复 135 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_declarative_fragment | 1989 | 296 |
| lf_video_production_complaint | 54 | 14 |
| lf_conversational_hedge_balance | 196 | 38 |
| lf_general_group_remark | 202 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cfda5b52d00faf640428fe83a10cd290f1222996ff1e067984185e21e75822d7 | 8cf52e2489c526d6c1e3d05f0ee8ebcb2921b312a61cd9b58b9a5ee887068598 |
| results/lf_votes.csv | 355dc3701e612c2c78dce261f1d3777d3707639719fe0018855555b3962e5d49 | 55a00c1b286bc2bd11eb0e5a7c9384d09ff9d734be4064c91535595259c40ca1 |
| simple_vote/weak_labels.csv | af52742efc2e32f8b57c9b8941f3e2a7f36a9c83bb6bc2cafa96583d7649bae9 | 3727d8b2e3926a405e340e573b8ef1e93b35e71061dca079f7e7c0ad7d3e3a3f |

</details>
