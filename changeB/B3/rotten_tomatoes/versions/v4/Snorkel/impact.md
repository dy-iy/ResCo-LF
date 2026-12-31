# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 388 | 59 |
| LF 覆盖 | 3017 → 3048 | 358 → 362 |
| LF 新增 / 丢失覆盖 | 116 / 85 | 19 / 15 |
| 聚合输出 | 3017 → 3048 | 358 → 362 |
| 新增 / 丢失输出 | 116 / 85 | 19 / 15 |
| 预测变化样本 | 216 | 35 |
| 类别翻转 | 15 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 65 → 71 | 6 → 8 |
| 概率变化样本 | 1877 | 238 |
| 最大概率差的均值 | 0.013635 | 0.017108 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.67% | 27.23% |
| 全量 Macro-F1 | 38.70% | 39.55% |

验证集：修复 12 · 退化 6 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 239 | 37 |
| lf_pos_craft_praise_lexicon | 45 | 9 |
| lf_neg_mild_dismissive_lex | 121 | 16 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6ef2a88cef8ef2950606a243b9f93b0f667c969254873ab510ceb118a2ebc8dd | 182fdeec04ac05e2e93b7cb3fc0b74be152afd70deaaa09187c8650f245764ad |
| results/lf_votes.csv | ff709c9aa5cc0ace46d2567bd8840df5590bd016eb34e2db252a7c07f7532b3f | 0cef38fcb2d13e1957619ad8b8d1e7c2527574ccfe092e376f798eff59728ff2 |
| Snorkel/weak_labels.csv | 00ed06014468da5dde55c29ef3cffdab7596fe68c006514378df1d378dbcbd33 | 552c44302deab1a652c5be43fafc98b6b585313b70925266280e1c0df6b0009b |

</details>
