# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 112 | 37 |
| LF 覆盖 | 1692 → 1711 | 259 → 267 |
| LF 新增 / 丢失覆盖 | 53 / 34 | 19 / 11 |
| 聚合输出 | 1685 → 1703 | 258 → 265 |
| 新增 / 丢失输出 | 55 / 37 | 19 / 12 |
| 预测变化样本 | 92 | 31 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 1 → 2 |
| 概率变化样本 | 92 | 31 |
| 最大概率差的均值 | 0.003286 | 0.007750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 12.40% |
| 全量 Macro-F1 | 20.05% | 21.73% |

验证集：修复 14 · 退化 7 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 43 | 15 |
| lf_sexist_generalization_lexicon | 58 | 19 |
| lf_sexist_violence_dehumanization | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 3d23c0769924d7991844606fb554fdc9e638b04082f08965d409c4bd09eaa9ee |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | e8db4ee788ebf67a4912c48ce623b055af07b0a0e61865d641c684cf8524261b |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 80525f3697b4a00c7cd34eb490a2f2b9cd054b5e829e7edb44fc238a4f520f1f |

</details>
