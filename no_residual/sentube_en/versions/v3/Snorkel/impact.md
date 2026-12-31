# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2179 | 339 |
| LF 覆盖 | 7390 → 8317 | 1109 → 1249 |
| LF 新增 / 丢失覆盖 | 930 / 3 | 142 / 2 |
| 聚合输出 | 7390 → 8317 | 1109 → 1249 |
| 新增 / 丢失输出 | 930 / 3 | 142 / 2 |
| 预测变化样本 | 936 | 144 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 47 → 50 | 3 → 3 |
| 概率变化样本 | 6464 | 998 |
| 最大概率差的均值 | 0.001859 | 0.002042 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.98% | 76.72% |
| 全量 Macro-F1 | 58.44% | 61.41% |

验证集：修复 142 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_tech_spec_discussion | 1469 | 274 |
| lf_personal_ownership_experience | 706 | 74 |
| lf_comparative_eval_nonpromo | 343 | 40 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a7efbd1a9ffb20e4e9cd94137fb10a81df1ccc303d569a7fd49f93eb6b3f8599 | 6eb6af182181c641304315a0af9ad89eb6e4031a15e1dceb03d84fd457ade72d |
| results/lf_votes.csv | 6e77f42273d0fbb1aada99993aaa9168be48b5f3b14196edeaa0a54425a9c119 | a9e02f78c8942c715e6b7030d1bd2bf3ec188ca0dd577f6a9cb0abe122d6b141 |
| Snorkel/weak_labels.csv | 2335557847409f1a5031ff194964d9e4d08f1a923908e5a1520ac92d04130bf6 | 94b1c697dced3dbe5d34810785ebe3b92ba1e7f83095a3d67d3fcfdae109b2f1 |

</details>
