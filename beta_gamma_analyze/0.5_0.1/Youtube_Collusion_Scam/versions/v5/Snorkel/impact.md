# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 129 | 54 |
| LF 覆盖 | 818 → 817 | 260 → 262 |
| LF 新增 / 丢失覆盖 | 7 / 8 | 3 / 1 |
| 聚合输出 | 818 → 817 | 260 → 262 |
| 新增 / 丢失输出 | 7 / 8 | 3 / 1 |
| 预测变化样本 | 19 | 4 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 22 → 20 | 6 → 7 |
| 概率变化样本 | 396 | 122 |
| 最大概率差的均值 | 0.009613 | 0.007683 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.12% | 84.09% |
| 全量 Macro-F1 | 90.48% | 91.19% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_debate_net_zero | 28 | 6 |
| lf_fomo_crypto_opportunity_one | 38 | 13 |
| lf_offtopic_banter_no_promo_zero | 6 | 1 |
| lf_platform_service_advice_chain_one | 53 | 32 |
| lf_critique_thread_no_promo_zero | 15 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6fe11198c1bf6a7d61ab1004b0c4142c94a522ef1334cb60aecf5638e52c0033 | d894bb28827dbe1436fb4417ef7ebcab98690da699947e3d9726b07991d4f5bf |
| results/lf_votes.csv | 29afa25271f23b1562cf93b01065341624e6b14692ad177b5aa077792ec7cb2d | d5d710c377334696f2f924beedc2a0714ca7c3a778b2d8bda822881b99f7a6cb |
| Snorkel/weak_labels.csv | 1f4678a7a19f114e0f7da84859bd0176e2152fd113173c3f9c0a0eb7e96f8516 | 59fa480c0bf87a10c22cf398bc5ffe42855ef385deb7522fe24d72aa8b993178 |

</details>
