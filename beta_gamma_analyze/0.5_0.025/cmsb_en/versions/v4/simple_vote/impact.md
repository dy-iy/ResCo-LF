# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 44 | 10 |
| LF 覆盖 | 559 → 566 | 73 → 77 |
| LF 新增 / 丢失覆盖 | 10 / 3 | 6 / 2 |
| 聚合输出 | 552 → 557 | 72 → 76 |
| 新增 / 丢失输出 | 10 / 5 | 6 / 2 |
| 预测变化样本 | 15 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 12 | 1 → 1 |
| 概率变化样本 | 16 | 8 |
| 最大概率差的均值 | 0.004160 | 0.015385 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.38% | 27.69% |
| 全量 Macro-F1 | 38.58% | 42.19% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 4 | 2 |
| lf_new_sexist_access_exclusion | 24 | 4 |
| lf_new_sexist_role_discomfort | 13 | 2 |
| lf_new_sexist_essentialist_trait | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 96cc016ef290031e317d8319106f589251eeb9b882604ab4d8a877be12de7276 | f52e54c7ba0e009edd6001ea4d94f2e3eaa3e1028fd7f6b758d2bc0b94f31309 |
| results/lf_votes.csv | 6bd58bdbf9ecfab9a12ea97c8c07b15e6a29411039c1715e79425c8b8e1a9413 | 8970276619be91825b1d9aa31e441bc2a23b0a7777b76d73b171d6ab1ee61865 |
| simple_vote/weak_labels.csv | 43774468c534f60d4f14c8f26b16a08a8f9771a984c19c6acf333866a7f71c09 | 0c18cc54f55bdccdd73e559d3f9c75a1c36f8103f70e61f5adbddda5d5054d53 |

</details>
