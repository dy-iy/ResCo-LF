# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 357 | 134 |
| LF 覆盖 | 556 → 664 | 183 → 221 |
| LF 新增 / 丢失覆盖 | 115 / 7 | 40 / 2 |
| 聚合输出 | 556 → 664 | 183 → 221 |
| 新增 / 丢失输出 | 115 / 7 | 40 / 2 |
| 预测变化样本 | 127 | 43 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 6 | 2 → 4 |
| 概率变化样本 | 469 | 155 |
| 最大概率差的均值 | 0.056329 | 0.079061 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 69.81% |
| 全量 Macro-F1 | 73.46% | 81.81% |

验证集：修复 38 · 退化 2 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 30 | 8 |
| lf_peer_disagreement_market_thread | 165 | 70 |
| lf_lure_phrase_multi_speaker | 162 | 57 |
| lf_clickbait_channel_critique | 20 | 16 |
| lf_holder_cycle_banter | 31 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | 8a5a8ff312ff66874b20a5b59811e4161ddc67da355284891252696a4ac69bb5 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 6af362c60284249b2179f04f26c701ec7ef3b54476235d82805ef2ae7c59089f |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | d1fb984a7cff3f70ab7f9a905fb08c7f4697df53cfde1712bc584c8cd3959ab6 |

</details>
