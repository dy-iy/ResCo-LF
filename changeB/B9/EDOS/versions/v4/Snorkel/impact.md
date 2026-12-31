# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3142 | 465 |
| LF 覆盖 | 1925 → 3734 | 296 → 560 |
| LF 新增 / 丢失覆盖 | 1888 / 79 | 279 / 15 |
| 聚合输出 | 1925 → 3734 | 296 → 560 |
| 新增 / 丢失输出 | 1888 / 79 | 279 / 15 |
| 预测变化样本 | 2048 | 310 |
| 类别翻转 | 81 | 16 |
| 投票未变但聚合预测变化 | 9 | 2 |
| LF 冲突 | 8 → 34 | 1 → 6 |
| 概率变化样本 | 3813 | 575 |
| 最大概率差的均值 | 0.043504 | 0.045591 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.40% | 22.30% |
| 全量 Macro-F1 | 13.37% | 24.84% |

验证集：修复 227 · 退化 9 · 新增误标 68


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_advice_no_insult | 92 | 15 |
| lf_new_sexist_slur_insult | 324 | 52 |
| lf_new_not_sexist_social_media | 2482 | 356 |
| lf_new_sexist_gender_mock | 19 | 10 |
| lf_new_not_sexist_analytical | 265 | 38 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 567e4dffe4ec46dc04bd9845233f5c5995659d57e0304332f892e3605012b5a5 | 7fcae16823ceb14f3011a189f6d4aae58e9326713d5930da4fb94fec344eb21b |
| results/lf_votes.csv | b0652b5d5d0d39f6b370436b5ce2b96b607c7dc9aea42f4d50ed7da421523267 | 006451074ba9feef253e8f697cf9cc4b3c7bf550b9c6a4fedc8c4f769c2fe7e3 |
| Snorkel/weak_labels.csv | b6e287705ac79e952f7a2187c9692e226dbba8dcd05036485081150ee36f3a5c | 915a39324db07a28989c6163734072e1d1a85b86363b3a253dbd99ca12ccbe1e |

</details>
