# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2701 | 417 |
| LF 覆盖 | 6014 → 6621 | 882 → 983 |
| LF 新增 / 丢失覆盖 | 688 / 81 | 115 / 14 |
| 聚合输出 | 5841 → 6400 | 860 → 959 |
| 新增 / 丢失输出 | 739 / 180 | 119 / 20 |
| 预测变化样本 | 929 | 140 |
| 类别翻转 | 10 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 322 → 457 | 47 → 56 |
| 概率变化样本 | 1082 | 167 |
| 最大概率差的均值 | 0.051591 | 0.057023 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.19% | 46.27% |
| 全量 Macro-F1 | 57.30% | 60.62% |

验证集：修复 89 · 退化 13 · 新增误标 31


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
| simple_vote/metrics.json | 212bd1cd8e4869caa28429096a7b727a29603d2d9b7a4aa8fa4e1cfe6bd29c26 | 6afcc058ac35b106ea50818313b036d2a51197b3f78f3af3b774b546f4e7c3b9 |
| results/lf_votes.csv | 9d34877d7a9d6fcb61002a336f7d800fb20e47fc91956ecd20386cf30c31c4b2 | 97d732cb7b3b5a96e99fce1d0c337d4d1991d0fb3b58e753e5bf4aaa32010782 |
| simple_vote/weak_labels.csv | 77b0c1c6e684e82d4167fdad2f1114059c5549df4dfebd6189ce0b90c9b661c4 | 5020d81beb77ba1eb2e40274b5b8d9ca9b93fdd47be2cb8114c8133e9048f4ea |

</details>
