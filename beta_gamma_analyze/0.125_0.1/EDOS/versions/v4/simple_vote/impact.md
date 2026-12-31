# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1893 | 272 |
| LF 覆盖 | 1711 → 2423 | 267 → 363 |
| LF 新增 / 丢失覆盖 | 724 / 12 | 100 / 4 |
| 聚合输出 | 1703 → 2409 | 265 → 363 |
| 新增 / 丢失输出 | 726 / 20 | 102 / 4 |
| 预测变化样本 | 747 | 106 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 20 | 2 → 1 |
| 概率变化样本 | 749 | 106 |
| 最大概率差的均值 | 0.026673 | 0.026333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.40% | 16.55% |
| 全量 Macro-F1 | 21.73% | 27.33% |

验证集：修复 84 · 退化 1 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_citation_context | 21 | 6 |
| lf_new_url_neutral_no_slur | 1597 | 225 |
| lf_new_female_generalization_derogation | 129 | 16 |
| lf_new_manosphere_lexicon | 139 | 19 |
| lf_new_emasculation_simile | 45 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3d23c0769924d7991844606fb554fdc9e638b04082f08965d409c4bd09eaa9ee | 58a7da84bcaae7ffbd274471814cf1482d633c0e50326bdcb64917d7c043ddd9 |
| results/lf_votes.csv | e8db4ee788ebf67a4912c48ce623b055af07b0a0e61865d641c684cf8524261b | 9dfb0b60e8d4b53f14c4d3096b9af30a6b8f389244f8255be16c7c66b7da2fbc |
| simple_vote/weak_labels.csv | 80525f3697b4a00c7cd34eb490a2f2b9cd054b5e829e7edb44fc238a4f520f1f | 77b8b67fe2eb9df34182e774b20c683112333922f975039dc5daa23ee4b61dec |

</details>
