# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2327 | 300 |
| LF 覆盖 | 5069 → 6209 | 717 → 873 |
| LF 新增 / 丢失覆盖 | 1140 / 0 | 156 / 0 |
| 聚合输出 | 5069 → 6209 | 717 → 873 |
| 新增 / 丢失输出 | 1140 / 0 | 156 / 0 |
| 预测变化样本 | 1240 | 166 |
| 类别翻转 | 100 | 10 |
| 投票未变但聚合预测变化 | 8 | 0 |
| LF 冲突 | 192 → 419 | 26 → 60 |
| 概率变化样本 | 6204 | 873 |
| 最大概率差的均值 | 0.087684 | 0.080448 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.68% | 40.90% |
| 全量 Macro-F1 | 48.78% | 55.67% |

验证集：修复 123 · 退化 7 · 新增误标 43


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_privacy_lex | 928 | 129 |
| lf_world_foreign_leader | 640 | 80 |
| lf_business_workplace_lex | 524 | 60 |
| lf_world_governance_lex | 291 | 47 |
| lf_world_incident_lex | 94 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d1c2b71a0c0c30904f5481995847a5a8027239e819852f3b8dcd31c47787cce8 | 45e99a20855f1a900ed696d8c73d3d3d00e2389403ea668576883d3819a2ed2d |
| results/lf_votes.csv | 31b7edf6f1fba3cc768d746b70bdc59a2c88528bda7e2bf7c3d5f16c72c6eb9f | 590965f0ebaae488aff320b687729e21b33a85bfcd47bb7b7c2a1624f25f30d3 |
| Snorkel/weak_labels.csv | 9e7c2a1052d0591fa036f01e8dd01f420cb1ee29562592fb96293210812ae58b | 728c35c5751cfb981a7c3293066f7c0e762a277e1d06adb1317cd6dc6d13fdfb |

</details>
