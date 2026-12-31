# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 2256 | 283 |
| LF 覆盖 | 4318 → 4879 | 539 → 614 |
| LF 新增 / 丢失覆盖 | 561 / 0 | 75 / 0 |
| 聚合输出 | 4201 → 4713 | 527 → 585 |
| 新增 / 丢失输出 | 598 / 86 | 74 / 16 |
| 预测变化样本 | 685 | 90 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 278 → 432 | 33 → 55 |
| 概率变化样本 | 826 | 107 |
| 最大概率差的均值 | 0.040819 | 0.043646 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.34% | 43.76% |
| 全量 Macro-F1 | 51.06% | 54.99% |

验证集：修复 56 · 退化 9 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_craft_failure_balance | 656 | 89 |
| lf_pos_ambition_vision_balance | 1332 | 158 |
| lf_neg_negated_praise_pattern | 179 | 21 |
| lf_pos_concessive_resolution | 89 | 15 |
| lf_neg_derivative_rehash_pattern | 99 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4ea124bb4ddf4253e3a7f461edc28bf47b68241d2c0fa4f8c2b6c55c365692a0 | f5c48a735780c41d1c4494b70de69c2245de41d3a533649e9fb9bd303109abc4 |
| results/lf_votes.csv | 28e5f661bd49969d2ae2fb75fe3656a5081a7f342b1f07097743733a54250a02 | a713aabddb579504a36ee599b07fbc674dedd338c4cf103e55531e869d75d9a5 |
| simple_vote/weak_labels.csv | 455dbfa09163ec7b3f2689fcc3c4819cdfc0ce32c11327f334679ba502834816 | e3d7ac38cc5826907e8535ab73e31d45ba573fab9dfca9ba2424a7de5a98cbaf |

</details>
