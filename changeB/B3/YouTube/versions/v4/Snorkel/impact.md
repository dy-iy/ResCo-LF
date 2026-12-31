# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 612 | 67 |
| LF 覆盖 | 967 → 1119 | 83 → 99 |
| LF 新增 / 丢失覆盖 | 182 / 30 | 17 / 1 |
| 聚合输出 | 967 → 1119 | 83 → 99 |
| 新增 / 丢失输出 | 182 / 30 | 17 / 1 |
| 预测变化样本 | 228 | 18 |
| 类别翻转 | 16 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 18 → 19 | 1 → 1 |
| 概率变化样本 | 1103 | 91 |
| 最大概率差的均值 | 0.103849 | 0.109704 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.67% | 80.83% |
| 全量 Macro-F1 | 78.49% | 88.01% |

验证集：修复 17 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_short_no_promo_ham | 250 | 37 |
| lf_directed_search_promo_spam | 259 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cc224d75d49b95e039924a20efe8aba25195495799497c7a60bd8b8547b43556 | 6c8a659aaba2350fccda14fe4f5019d5e922b3de3d944425c9f5eb7d11e52f60 |
| results/lf_votes.csv | 3dd3ad01674c82a0df971c8d1cfe74db3c6de7f8d96718469914d71c7eb1f77d | 5baea4acfca697bba82c983d05cd565a0f7cc176dfb915add180c9a84d25e5ed |
| Snorkel/weak_labels.csv | 7ba0d109a0224295be38a2ba967ac09060193a3017acd0215770d27b230e34bd | ce053d4211b76b1e309d1004d0b3f853bb8e1cf378c8342de99ee42590bd2ac9 |

</details>
