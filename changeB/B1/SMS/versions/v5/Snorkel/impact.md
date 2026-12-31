# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 248 | 28 |
| LF 覆盖 | 2989 → 3006 | 318 → 324 |
| LF 新增 / 丢失覆盖 | 17 / 0 | 6 / 0 |
| 聚合输出 | 2989 → 3006 | 318 → 324 |
| 新增 / 丢失输出 | 17 / 0 | 6 / 0 |
| 预测变化样本 | 17 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 4 | 0 → 0 |
| 概率变化样本 | 576 | 66 |
| 最大概率差的均值 | 0.016318 | 0.022231 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.20% | 64.40% |
| 全量 Macro-F1 | 81.71% | 84.47% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_subscription_billing | 248 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | efec5a1e2194e61a437c7a141fccd06e16b9be577eae4b97710a256ceeb62938 | 1f6b47ccdfacf8698602f53a73b95c261be5c9ff02c92b879a469d6a1b67bc45 |
| results/lf_votes.csv | 744ee2d62bd23f6f451c337f87e9650dc866324f59389de7bae326c7f3a1531e | cccb8d0260f663e7d2c7e9ec8f34550cdfce57caec6e8ff070244eb099138188 |
| Snorkel/weak_labels.csv | 19aafcc766f0eefbb55d9dbc033d7b4f8cf618cb8f3c18fba948b72e49c5f02a | 062885caa3f5bbb26d46eb1ea206ee3e6fa79ceb523ed45737ccc94d44ceba20 |

</details>
