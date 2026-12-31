# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 905 | 222 |
| LF 覆盖 | 8317 → 8539 | 1249 → 1294 |
| LF 新增 / 丢失覆盖 | 222 / 0 | 45 / 0 |
| 聚合输出 | 8317 → 8539 | 1249 → 1294 |
| 新增 / 丢失输出 | 222 / 0 | 45 / 0 |
| 预测变化样本 | 222 | 45 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 50 → 51 | 3 → 3 |
| 概率变化样本 | 6325 | 1012 |
| 最大概率差的均值 | 0.000506 | 0.000659 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.72% | 79.53% |
| 全量 Macro-F1 | 61.41% | 62.30% |

验证集：修复 45 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_profanity_rant_nonpromo | 815 | 200 |
| lf_timestamp_video_reaction | 76 | 22 |
| lf_discourse_hedge_qualify | 23 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6eb6af182181c641304315a0af9ad89eb6e4031a15e1dceb03d84fd457ade72d | 4defcf88cc82d70087d12c8e17d94160f6bcc9f1a551a22ca17bf1aecc211be4 |
| results/lf_votes.csv | a9e02f78c8942c715e6b7030d1bd2bf3ec188ca0dd577f6a9cb0abe122d6b141 | 64cdb8a459bff4d171ae7192828af9d61e0f12d32d0fc96ced69c9e024e7eb3d |
| Snorkel/weak_labels.csv | 94b1c697dced3dbe5d34810785ebe3b92ba1e7f83095a3d67d3fcfdae109b2f1 | 9f70c4babd09bf4da3f961cd4b6d8a93a2c5d5cc7352f988dbcc2dee69448fdf |

</details>
