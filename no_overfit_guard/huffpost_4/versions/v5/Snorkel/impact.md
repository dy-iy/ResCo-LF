# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2701 | 417 |
| LF 覆盖 | 6014 → 6621 | 882 → 983 |
| LF 新增 / 丢失覆盖 | 688 / 81 | 115 / 14 |
| 聚合输出 | 6014 → 6621 | 882 → 983 |
| 新增 / 丢失输出 | 688 / 81 | 115 / 14 |
| 预测变化样本 | 935 | 151 |
| 类别翻转 | 166 | 22 |
| 投票未变但聚合预测变化 | 16 | 2 |
| LF 冲突 | 322 → 457 | 47 → 56 |
| 概率变化样本 | 6340 | 943 |
| 最大概率差的均值 | 0.068606 | 0.075754 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.67% | 46.59% |
| 全量 Macro-F1 | 57.51% | 60.49% |

验证集：修复 93 · 退化 20 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_digital_tech | 370 | 67 |
| lf_sports_human_feature | 1342 | 192 |
| lf_world_authority_event | 559 | 90 |
| lf_biz_career_secondperson | 121 | 21 |
| lf_scitech_social_platform | 576 | 96 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 14237707e0b279afb57bc394c684913b0d7f019117d730233fa08f8ed0f28276 | 276bd343ea17c1746d64dd6c2a050d942f720f84155bb2e2c6c2dabb6a07a28b |
| results/lf_votes.csv | 9d34877d7a9d6fcb61002a336f7d800fb20e47fc91956ecd20386cf30c31c4b2 | 97d732cb7b3b5a96e99fce1d0c337d4d1991d0fb3b58e753e5bf4aaa32010782 |
| Snorkel/weak_labels.csv | 160fd2981fc3b600d57dcfc82b15c66bbc7212db75610ad76e73c7f20964bd2a | 7ae51ee5a2867c698f4d7c87d07aa4f507d7110468e790dfc7b170fb8eaad18e |

</details>
