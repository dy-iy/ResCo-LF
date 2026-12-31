# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 88 | 18 |
| LF 覆盖 | 566 → 616 | 77 → 91 |
| LF 新增 / 丢失覆盖 | 50 / 0 | 14 / 0 |
| 聚合输出 | 557 → 604 | 76 → 91 |
| 新增 / 丢失输出 | 50 / 3 | 15 / 0 |
| 预测变化样本 | 53 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 15 | 1 → 1 |
| 概率变化样本 | 53 | 15 |
| 最大概率差的均值 | 0.014536 | 0.027564 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.69% | 33.08% |
| 全量 Macro-F1 | 42.19% | 48.87% |

验证集：修复 14 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_gender_norm_policing | 54 | 10 |
| lf_new_nonsexist_equality_respect | 16 | 5 |
| lf_new_sexist_disclaimer_but | 15 | 2 |
| lf_new_sexist_double_standard | 3 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f52e54c7ba0e009edd6001ea4d94f2e3eaa3e1028fd7f6b758d2bc0b94f31309 | eced7f2882e49cfd386b87ab284f47eefbcc4608de410ef4b0b20b53050fa176 |
| results/lf_votes.csv | 8970276619be91825b1d9aa31e441bc2a23b0a7777b76d73b171d6ab1ee61865 | 67a1f205f5922b1fdcfd057e9184f0abb18741a823c3147251a934f3936706a6 |
| simple_vote/weak_labels.csv | 0c18cc54f55bdccdd73e559d3f9c75a1c36f8103f70e61f5adbddda5d5054d53 | d2208b71ad5a170708d412872a5be2227d9153005c5c95a0c42e2f180fe12c83 |

</details>
