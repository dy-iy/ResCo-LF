# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 388 | 59 |
| LF 覆盖 | 3017 → 3048 | 358 → 362 |
| LF 新增 / 丢失覆盖 | 116 / 85 | 19 / 15 |
| 聚合输出 | 2974 → 3006 | 354 → 356 |
| 新增 / 丢失输出 | 126 / 94 | 18 / 16 |
| 预测变化样本 | 221 | 34 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 65 → 71 | 6 → 8 |
| 概率变化样本 | 229 | 34 |
| 最大概率差的均值 | 0.013087 | 0.015962 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.48% | 27.04% |
| 全量 Macro-F1 | 38.52% | 39.42% |

验证集：修复 12 · 退化 6 · 新增误标 6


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
| simple_vote/metrics.json | 307de5905cf63c3c2362c953ff1f688cf6036a2c928ac2560e9e64acf60ac3da | c4a410d0c384bc5e1b20db1d16125e277aa5da2b10bf12f28ab01c1c4b393e76 |
| results/lf_votes.csv | ff709c9aa5cc0ace46d2567bd8840df5590bd016eb34e2db252a7c07f7532b3f | 0cef38fcb2d13e1957619ad8b8d1e7c2527574ccfe092e376f798eff59728ff2 |
| simple_vote/weak_labels.csv | a47837021f005937e90f08f7d680341bf39b78c861390a0a92d1dbd3bd02455d | d128d839fb9483421f05ff90259d4215138599bfbce7f08e8094a02a428404c6 |

</details>
