# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 95 | 18 |
| LF 覆盖 | 868 → 903 | 117 → 123 |
| LF 新增 / 丢失覆盖 | 35 / 0 | 6 / 0 |
| 聚合输出 | 868 → 903 | 117 → 123 |
| 新增 / 丢失输出 | 35 / 0 | 6 / 0 |
| 预测变化样本 | 333 | 44 |
| 类别翻转 | 298 | 38 |
| 投票未变但聚合预测变化 | 294 | 38 |
| LF 冲突 | 11 → 12 | 0 → 0 |
| 概率变化样本 | 874 | 120 |
| 最大概率差的均值 | 0.071541 | 0.071931 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.46% | 44.23% |
| 全量 Macro-F1 | 39.53% | 57.64% |

验证集：修复 42 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_height_question | 12 | 5 |
| lf_new_sexist_disclaimer_gender | 83 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b52132d7f27edc58283a3978a1caf8934ff1e0f13f13264936fe21a8a516e081 | bbbb31b9150208d215db0742892ee5fb12e145c9133bb8ae2b3f936c1e0cac95 |
| results/lf_votes.csv | c84dbb13697467421a6335ac0d20bd177e5e75c7e6ed9b16a8b849a82cff0fef | 232ccffb01538d5990188e992fdbe53973775edeace03ee460563f9a43871ba2 |
| Snorkel/weak_labels.csv | aab832d9e8b8be7830b0deb7895b4b43e3ae83b6f8e0ed6d456f37f4df5071e5 | 68eac4dfbefb45ff115139ab9ef13341a56b5ff1de5dcdd79de85217b450b531 |

</details>
