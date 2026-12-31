# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3109 | 392 |
| LF 覆盖 | 5819 → 6868 | 879 → 1005 |
| LF 新增 / 丢失覆盖 | 1049 / 0 | 126 / 0 |
| 聚合输出 | 5819 → 6868 | 879 → 1005 |
| 新增 / 丢失输出 | 1049 / 0 | 126 / 0 |
| 预测变化样本 | 1049 | 127 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 36 | 0 → 2 |
| 概率变化样本 | 3729 | 535 |
| 最大概率差的均值 | 0.002452 | 0.002600 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.87% | 61.67% |
| 全量 Macro-F1 | 62.19% | 63.69% |

验证集：修复 126 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_explanatory_causal_comment | 1496 | 202 |
| lf_short_praise_no_promo | 1372 | 169 |
| lf_hedged_device_sentiment | 356 | 35 |
| lf_comparative_upgrade_talk | 265 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c61fd7f9dbfa9a76ae368f642127b5b2eaec36a24fdbe51eef00313508388057 | a2ebd68ce3c492d084ae49bf33c05d50d0c85b2e9245386360d67ab5101c7418 |
| results/lf_votes.csv | 516f3e87dee77ef5f42a78502af854c7ed58a73ae8b18d5ef6ee88b31ee1a94c | 355dc3701e612c2c78dce261f1d3777d3707639719fe0018855555b3962e5d49 |
| Snorkel/weak_labels.csv | 78cb2ddd1f7a44effed4f70680c4ce6541c858d4e91147b9d6a2239e462f9f25 | e925525e0326f18b835949e363a5b16d2d96c0fede76482a2a433134f3dd8991 |

</details>
