# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 615 | 85 |
| LF 覆盖 | 7481 → 7526 | 943 → 952 |
| LF 新增 / 丢失覆盖 | 65 / 20 | 11 / 2 |
| 聚合输出 | 7481 → 7526 | 943 → 952 |
| 新增 / 丢失输出 | 65 / 20 | 11 / 2 |
| 预测变化样本 | 109 | 16 |
| 类别翻转 | 24 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 136 → 141 | 25 → 24 |
| 概率变化样本 | 5886 | 735 |
| 最大概率差的均值 | 0.002707 | 0.003819 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.62% | 64.12% |
| 全量 Macro-F1 | 53.29% | 54.63% |

验证集：修复 10 · 退化 3 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonscam_generic_job_cues | 45 | 7 |
| lf_scam_redirect_or_truncated_pitch | 42 | 6 |
| lf_scam_multi_title_hiring_sprint | 16 | 3 |
| lf_nonscam_degree_or_certification_requirements | 538 | 72 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c45945310c5f5d2d3c6d6db50b69202049f9dac452c534f773314f61c91d1bbf | f92cac2ee2127cf9ac394655aaeb147e4a372bd33192608daa0b97c4a95b1435 |
| results/lf_votes.csv | 896dec841d97bda6b7492ab2cd4cf5659ce501e6ee5bd9c2c03e29bda1f696b6 | 5dfd0ada1907afc4854350eb313e2f2c5c1a642fa9787aa20e19fdea065cdb30 |
| Snorkel/weak_labels.csv | 84a1838fec5f7a913cfb5642c6fc7fa85b044d50c93ca0fbaa0a0b0f98bbd0d8 | 4a0f6ccc444a06d7f3a3191a4fc54126f0d95a42d617e839eb4e5a8af87e6e88 |

</details>
