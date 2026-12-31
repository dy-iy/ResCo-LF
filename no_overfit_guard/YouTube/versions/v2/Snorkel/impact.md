# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 713 | 67 |
| LF 覆盖 | 464 → 898 | 37 → 79 |
| LF 新增 / 丢失覆盖 | 434 / 0 | 42 / 0 |
| 聚合输出 | 464 → 898 | 37 → 79 |
| 新增 / 丢失输出 | 434 / 0 | 42 / 0 |
| 预测变化样本 | 438 | 48 |
| 类别翻转 | 4 | 6 |
| 投票未变但聚合预测变化 | 4 | 5 |
| LF 冲突 | 1 → 8 | 0 → 1 |
| 概率变化样本 | 898 | 79 |
| 最大概率差的均值 | 0.188943 | 0.250164 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 60.00% |
| 全量 Macro-F1 | 45.91% | 72.24% |

验证集：修复 42 · 退化 6 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_praise | 305 | 40 |
| lf_checkout_solicit | 399 | 23 |
| lf_promo_listing_repeat | 19 | 5 |
| lf_address_praise | 7 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fff7658bfd5e854a4727bf7fabda319bd1178ed2e383a74cc8539878f450d2c7 | c9a0c31bdb112291bf8c19819d4df2b18cc829219e75294b66dc745371cf6a78 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 70faea0b285414228e26ce345077ddbbfbd9508e077b5d2e1391f18d207a1591 |
| Snorkel/weak_labels.csv | ca182259416c543366779ef373d06cebb92fb825263967d85341ceea07e94db1 | df7f3ebb9e16b393d424ff6b062d2edb53bacc853e23120409d347211dfc134b |

</details>
