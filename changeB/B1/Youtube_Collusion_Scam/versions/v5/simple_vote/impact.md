# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 80 | 26 |
| LF 覆盖 | 551 → 597 | 188 → 204 |
| LF 新增 / 丢失覆盖 | 46 / 0 | 16 / 0 |
| 聚合输出 | 546 → 592 | 185 → 201 |
| 新增 / 丢失输出 | 46 / 0 | 16 / 0 |
| 预测变化样本 | 46 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 6 | 3 → 3 |
| 概率变化样本 | 46 | 16 |
| 最大概率差的均值 | 0.018312 | 0.025974 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.77% | 63.64% |
| 全量 Macro-F1 | 73.98% | 77.57% |

验证集：修复 15 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_guru_warning_boilerplate | 80 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b68e401b1be246a02078ca64f50beed203b5ca783316deb9c16efbdddcdae50a | 657777ae299ad7b6705c0e9bcf9ddf73c3950ba3d4cd63516dabd72fa0d5b74b |
| results/lf_votes.csv | b0b0b41c700d709b99d98578c2775d1fa937fbd403705a03e877ba7245acd91d | 261cf043e3446536ad4327866b4050d60d7dd71e86ebd7b43b4da0aa037743d7 |
| simple_vote/weak_labels.csv | 2f36966455288c2d2cb3ae4bf54161d954c070da1c9a8e5a68294f6480c98e3a | ea9439560e302c07b7b3a8fed2dfecabd5e00616be31e53d929d4533f47bb9db |

</details>
