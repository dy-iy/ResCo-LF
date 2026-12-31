# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 152 | 20 |
| LF 覆盖 | 421 → 557 | 53 → 73 |
| LF 新增 / 丢失覆盖 | 136 / 0 | 20 / 0 |
| 聚合输出 | 416 → 550 | 53 → 73 |
| 新增 / 丢失输出 | 136 / 2 | 20 / 0 |
| 预测变化样本 | 138 | 20 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 8 | 0 → 0 |
| 概率变化样本 | 138 | 20 |
| 最大概率差的均值 | 0.037667 | 0.038462 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.08% | 25.00% |
| 全量 Macro-F1 | 28.37% | 36.82% |

验证集：修复 18 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_mkr_banter | 117 | 15 |
| lf_new_sexist_role_denial | 31 | 3 |
| lf_new_sexist_essentialist_claim | 5 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 65aa775a64710401a3ccd9094f93082d837d460ebd7891e20727d4dd2620ca5d | 9c478287bbb3adbe34a1f824a3a3c3dc819a279dc0e3db58661453e2581d5fee |
| results/lf_votes.csv | 2c8ebcd8b31cf47ca03aa11e35b08e6bcefbd7da3b0a4af4bdf1941ca7402f65 | 34de072e3e86ae948566c3bfc0c5aa0dbe529445f5e878bf18abaef3a059515e |
| simple_vote/weak_labels.csv | d72453bca57c62cd91ef887315c5364778a23ed4318ad2392f29dd6dc30b6ea9 | 25e0047a431b748653086835b080227b1e929bb3b21ac1dd3b2b5c40146dde9a |

</details>
