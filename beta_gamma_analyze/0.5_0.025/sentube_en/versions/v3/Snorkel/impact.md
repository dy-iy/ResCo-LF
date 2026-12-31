# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 5281 | 748 |
| LF 覆盖 | 3079 → 6452 | 417 → 921 |
| LF 新增 / 丢失覆盖 | 3373 / 0 | 504 / 0 |
| 聚合输出 | 3079 → 6452 | 417 → 921 |
| 新增 / 丢失输出 | 3373 / 0 | 504 / 0 |
| 预测变化样本 | 3397 | 506 |
| 类别翻转 | 24 | 2 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 37 → 44 | 3 → 4 |
| 概率变化样本 | 4221 | 623 |
| 最大概率差的均值 | 0.008163 | 0.008341 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 25.09% | 56.30% |
| 全量 Macro-F1 | 35.78% | 56.00% |

验证集：修复 500 · 退化 0 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_conversational_reaction | 2738 | 359 |
| lf_link_gadget_claim_spam | 8 | 5 |
| lf_search_web_pitch_spam | 89 | 5 |
| lf_device_vehicle_discussion | 2484 | 359 |
| lf_casual_laughter_banter | 1295 | 219 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b8e6e4c549a96aa7f8f405d8f4092619d0c65f327cc3f4d922b123adc89624a6 | cec62efe25356ad66b0008db2694ef5209980728ed530eba678a89fb408fd1a3 |
| results/lf_votes.csv | 9641486796d476ee761b961035c61f6b2800da499f48fbd4e9223b5fbd9958ed | a85b5ad76e798f00756bdc87ea7e685e096b61e714d5912198db65e32931ecad |
| Snorkel/weak_labels.csv | cea591543a1bfc1cc6cb9b66337bac9b491c103e9603172b748e6fb433d81396 | a4fb71a436f6379afb8b6e00541af22852a6bf7f40ab8c63fa84df9db7277d37 |

</details>
