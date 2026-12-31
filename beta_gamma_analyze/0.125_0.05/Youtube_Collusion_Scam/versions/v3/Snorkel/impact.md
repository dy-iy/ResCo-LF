# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 490 | 156 |
| LF 覆盖 | 556 → 699 | 183 → 225 |
| LF 新增 / 丢失覆盖 | 153 / 10 | 45 / 3 |
| 聚合输出 | 556 → 699 | 183 → 225 |
| 新增 / 丢失输出 | 153 / 10 | 45 / 3 |
| 预测变化样本 | 170 | 49 |
| 类别翻转 | 7 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 3 | 2 → 2 |
| 概率变化样本 | 507 | 160 |
| 最大概率差的均值 | 0.074949 | 0.090730 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 72.40% |
| 全量 Macro-F1 | 73.46% | 84.15% |

验证集：修复 45 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 28 | 8 |
| lf_trading_promo_net_lexicon | 255 | 81 |
| lf_multispeaker_discussion_no_promo | 152 | 49 |
| lf_platform_seek_service_reply | 156 | 59 |
| lf_crypto_topic_no_promo | 63 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | eb8afba4de8fac06745232fe22e2e5d0805b8e0d5a47762058e09ef67e3821f5 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | bbf5fd6f5a439e22caf58fc81c905ba6327156e4d5665c0c4d723b4962e07d8b |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | 0cf388fbaaf9963d0a46427d8bf994a0b6e2c6575a6d371893e072fb17b3d088 |

</details>
