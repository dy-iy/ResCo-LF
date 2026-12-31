# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 559 | 75 |
| LF 覆盖 | 466 → 817 | 57 → 105 |
| LF 新增 / 丢失覆盖 | 352 / 1 | 51 / 3 |
| 聚合输出 | 461 → 799 | 57 → 104 |
| 新增 / 丢失输出 | 346 / 8 | 50 / 3 |
| 预测变化样本 | 354 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 18 | 0 → 2 |
| 概率变化样本 | 354 | 54 |
| 最大概率差的均值 | 0.097093 | 0.103205 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 32.69% |
| 全量 Macro-F1 | 29.82% | 43.74% |

验证集：修复 35 · 退化 0 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 1 | 3 |
| lf_nonsexist_hashtag_banter | 473 | 62 |
| lf_sexist_ability_dismissal | 59 | 4 |
| lf_sexist_negative_stereotype_lex | 20 | 3 |
| lf_sexist_prescriptive_role | 25 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | f881d43035595abd0e6e31c04bb83928575d63066647edadb5c42e2b3c4dab15 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 46b2e20dd326c2e71c67a3869b8fae76d9078fc8c0860d167d933f0ad448f98e |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | f8af4e88471f63f4de7063b5f81e62aafdcdf15ee31b10119f04211ae025f904 |

</details>
