# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 559 | 75 |
| LF 覆盖 | 466 → 817 | 57 → 105 |
| LF 新增 / 丢失覆盖 | 352 / 1 | 51 / 3 |
| 聚合输出 | 466 → 817 | 57 → 105 |
| 新增 / 丢失输出 | 352 / 1 | 51 / 3 |
| 预测变化样本 | 370 | 54 |
| 类别翻转 | 17 | 0 |
| 投票未变但聚合预测变化 | 6 | 0 |
| LF 冲突 | 5 → 18 | 0 → 2 |
| 概率变化样本 | 791 | 105 |
| 最大概率差的均值 | 0.099121 | 0.096708 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 32.69% |
| 全量 Macro-F1 | 30.09% | 43.90% |

验证集：修复 35 · 退化 0 · 新增误标 16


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
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 053bc337186348a997ab01ca250be049397d775ea7ed0180fd474faef6f86955 |
| results/lf_votes.csv | 076e0703dbed7cca1b3581c5ddf42cb071454fdd36a90568c05c51575903161c | 46b2e20dd326c2e71c67a3869b8fae76d9078fc8c0860d167d933f0ad448f98e |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 631a12097197a8b32ae028fc6decca894f93b4373108bbbe0adf9dcd7de0f061 |

</details>
