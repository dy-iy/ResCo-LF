# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3109 | 392 |
| LF 覆盖 | 5819 → 6868 | 879 → 1005 |
| LF 新增 / 丢失覆盖 | 1049 / 0 | 126 / 0 |
| 聚合输出 | 5801 → 6845 | 879 → 1004 |
| 新增 / 丢失输出 | 1055 / 11 | 126 / 1 |
| 预测变化样本 | 1067 | 127 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 36 | 0 → 2 |
| 概率变化样本 | 1070 | 128 |
| 最大概率差的均值 | 0.047018 | 0.039846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.87% | 62.67% |
| 全量 Macro-F1 | 81.82% | 84.12% |

验证集：修复 126 · 退化 1 · 新增误标 0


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
| simple_vote/metrics.json | 7f4954a74e0410e9ae4e1e4a806f76b4e987c9c3c570a2f035eb2caec46db798 | cfda5b52d00faf640428fe83a10cd290f1222996ff1e067984185e21e75822d7 |
| results/lf_votes.csv | 516f3e87dee77ef5f42a78502af854c7ed58a73ae8b18d5ef6ee88b31ee1a94c | 355dc3701e612c2c78dce261f1d3777d3707639719fe0018855555b3962e5d49 |
| simple_vote/weak_labels.csv | ad4fc0a6e8d2b59831a16f3e16031977111855cda947e37279dfd20472cd76ed | af52742efc2e32f8b57c9b8941f3e2a7f36a9c83bb6bc2cafa96583d7649bae9 |

</details>
