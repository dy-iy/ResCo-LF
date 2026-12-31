# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 86 | 13 |
| LF 覆盖 | 612 → 644 | 83 → 87 |
| LF 新增 / 丢失覆盖 | 48 / 16 | 8 / 4 |
| 聚合输出 | 607 → 638 | 83 → 87 |
| 新增 / 丢失输出 | 51 / 20 | 8 / 4 |
| 预测变化样本 | 72 | 12 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 8 | 0 → 0 |
| 概率变化样本 | 72 | 12 |
| 最大概率差的均值 | 0.019839 | 0.023077 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.23% | 31.92% |
| 全量 Macro-F1 | 42.63% | 46.76% |

验证集：修复 8 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_mkr_banter | 19 | 4 |
| lf_new_sexist_negative_trait | 21 | 3 |
| lf_new_nonsexist_antisexist_condemn | 3 | 2 |
| lf_new_sexist_notsexist_hashtag | 37 | 4 |
| lf_new_sexist_lady_propriety | 9 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3aed131fec36a0185d4d34391806de28e17b29fe0457120102cc9c558b75b911 | f03017d7cdadf1a662a268d9a4d1a01b47c97beebdd8714d116be4f31649eb12 |
| results/lf_votes.csv | 6c651bf717cef1d75b0f62678b8ed05daa856f7dfe169556bb3cddc2d17a24d1 | 250f9d2731fdc9b3a4421c435790bc97db0d21e2ad6a72990289260695285684 |
| simple_vote/weak_labels.csv | b948b1de68458386d5d2fdb14f7b4527384a59029d3ce4952208b8b9155afb22 | ee92b637dfd30e7efa938e32bd8cb05ab76276ab8b80395eccc073d9c9d89b60 |

</details>
