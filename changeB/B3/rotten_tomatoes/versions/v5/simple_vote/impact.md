# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1241 | 154 |
| LF 覆盖 | 3017 → 3455 | 358 → 420 |
| LF 新增 / 丢失覆盖 | 438 / 0 | 62 / 0 |
| 聚合输出 | 2974 → 3390 | 354 → 413 |
| 新增 / 丢失输出 | 447 / 31 | 61 / 2 |
| 预测变化样本 | 479 | 63 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 65 → 120 | 6 → 12 |
| 概率变化样本 | 504 | 66 |
| 最大概率差的均值 | 0.028335 | 0.030516 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.48% | 30.80% |
| 全量 Macro-F1 | 38.52% | 42.58% |

验证集：修复 47 · 退化 1 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_affect_entertainment_lex | 940 | 119 |
| lf_neg_underwhelm_lex_balance | 227 | 28 |
| lf_pos_concessive_uplift | 151 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 307de5905cf63c3c2362c953ff1f688cf6036a2c928ac2560e9e64acf60ac3da | 393b3670ce9e3c869a6f5ae286caa7293571f78f3565226d48b23c7831058972 |
| results/lf_votes.csv | ff709c9aa5cc0ace46d2567bd8840df5590bd016eb34e2db252a7c07f7532b3f | f98834b386a402bdee244bb1d10b31d1aed3cb5b3e859c2c4ef138d94618647c |
| simple_vote/weak_labels.csv | a47837021f005937e90f08f7d680341bf39b78c861390a0a92d1dbd3bd02455d | cec3ca36514adc465803b9b9f3f86f9552d555f5f01969d52a7933fc945f7944 |

</details>
