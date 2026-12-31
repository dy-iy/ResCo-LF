# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 52 | 16 |
| LF 覆盖 | 557 → 586 | 73 → 81 |
| LF 新增 / 丢失覆盖 | 32 / 3 | 11 / 3 |
| 聚合输出 | 550 → 580 | 73 → 81 |
| 新增 / 丢失输出 | 33 / 3 | 11 / 3 |
| 预测变化样本 | 36 | 14 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 8 | 0 → 0 |
| 概率变化样本 | 36 | 14 |
| 最大概率差的均值 | 0.009691 | 0.026923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.00% | 28.46% |
| 全量 Macro-F1 | 36.82% | 42.35% |

验证集：修复 9 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 3 | 3 |
| lf_new_sexist_female_general_negative | 47 | 8 |
| lf_new_sexist_notsexist_feminist | 6 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9c478287bbb3adbe34a1f824a3a3c3dc819a279dc0e3db58661453e2581d5fee | 262f8200faadd4b2f20b5f11dbc03e53dce0c6dd071b10b830f29cda4d844065 |
| results/lf_votes.csv | 34de072e3e86ae948566c3bfc0c5aa0dbe529445f5e878bf18abaef3a059515e | 25f671b9c7e843739a84b01fe87e3855a4dfa404e3f589ee197cd095340605e7 |
| simple_vote/weak_labels.csv | 25e0047a431b748653086835b080227b1e929bb3b21ac1dd3b2b5c40146dde9a | 8e5343274b7e40e82a9dc0a4f9a4a879ea7f8bb2a6c04af16c79a1c43c3025ef |

</details>
