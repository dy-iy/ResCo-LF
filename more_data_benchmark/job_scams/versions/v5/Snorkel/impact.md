# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 6769 | 839 |
| LF 覆盖 | 9635 → 9244 | 1217 → 1174 |
| LF 新增 / 丢失覆盖 | 22 / 413 | 2 / 45 |
| 聚合输出 | 9635 → 9244 | 1217 → 1174 |
| 新增 / 丢失输出 | 22 / 413 | 2 / 45 |
| 预测变化样本 | 440 | 48 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 293 → 334 | 52 → 57 |
| 概率变化样本 | 7544 | 961 |
| 最大概率差的均值 | 0.003547 | 0.003853 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.02% | 79.00% |
| 全量 Macro-F1 | 56.55% | 56.84% |

验证集：修复 1 · 退化 44 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_prof_role_lexicon | 6715 | 829 |
| lf_apply_via_link_pitch | 60 | 7 |
| lf_anonymous_boilerplate_duties | 23 | 8 |
| lf_cv_email_fast_processing | 13 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65e5d670d47ac40c50444b386d45361bedd60fc78c8fd630390898c7198f557f | ec7ef316e8f990991d925291fa7bd56f60e3f53e78c9c4a22385873ebcf14300 |
| results/lf_votes.csv | f4c2f7c5d8346d85a42b95ccbcf96fc88bf900ab8021252a6ea3633eb11dc82c | bc395a8237b04658613a4cfe2f2ccb2953b6abfeda398c8572607ecc68fd4828 |
| Snorkel/weak_labels.csv | 51a203a086c541eddaf0f4f1ce39b61e3d7e7889b195c9c0226f3255bff1feef | 13c45042bdb2ca6e21f7b8afeaf513c80479b25a57bebb8c2b7238fd435778f9 |

</details>
