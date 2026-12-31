# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 336 | 35 |
| LF 覆盖 | 501 → 610 | 67 → 74 |
| LF 新增 / 丢失覆盖 | 109 / 0 | 7 / 0 |
| 聚合输出 | 501 → 610 | 67 → 74 |
| 新增 / 丢失输出 | 109 / 0 | 7 / 0 |
| 预测变化样本 | 118 | 8 |
| 类别翻转 | 9 | 1 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 5 → 5 | 0 → 0 |
| 概率变化样本 | 609 | 74 |
| 最大概率差的均值 | 0.074795 | 0.056451 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 17.69% | 20.77% |
| 全量 Macro-F1 | 27.17% | 30.70% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_has_link | 336 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e4b3416aa919b67eb8b99d6f0e847dfc7693e3ed57d3ccd360fd42632c526830 | 8b4d14f12fcb4ae864b84e5a37b6ed01002ea454c15e0523e9ef5ba0061aa39f |
| results/lf_votes.csv | 49961dc6e835899d7ecd62cf45c6297cc20a596d25586cadec76bca205dc83f5 | 7aa25738ac652aba0cffd841730ff21f7a918837b7a3def60580d27f5750eaec |
| Snorkel/weak_labels.csv | c0bb72dde2be27744356402bb4c7e69798d4cb77e4fc09d0242beee0af62d4a2 | 4ef8bb22cba6f4f2ad6436cb78dc68583a434c02e2cf0298df9d509d6e92f1f9 |

</details>
