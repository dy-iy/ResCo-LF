# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 2032 | 206 |
| LF 覆盖 | 2403 → 3220 | 271 → 363 |
| LF 新增 / 丢失覆盖 | 817 / 0 | 92 / 0 |
| 聚合输出 | 2403 → 3220 | 271 → 363 |
| 新增 / 丢失输出 | 817 / 0 | 92 / 0 |
| 预测变化样本 | 1043 | 114 |
| 类别翻转 | 226 | 22 |
| 投票未变但聚合预测变化 | 212 | 22 |
| LF 冲突 | 20 → 21 | 1 → 1 |
| 概率变化样本 | 2423 | 274 |
| 最大概率差的均值 | 0.029427 | 0.030536 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.40% | 72.00% |
| 全量 Macro-F1 | 65.47% | 87.61% |

验证集：修复 113 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_smalltalk_lexicon | 1351 | 126 |
| lf_spam_premium_chatline | 35 | 5 |
| lf_ham_social_event_chat | 396 | 46 |
| lf_ham_first_person_narrative | 910 | 89 |
| lf_ham_reflective_feeling | 311 | 37 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a7666d9dd79a65de9fe07f5a545dbcaeca259ff0cad8383b0b29f6e11ecb10fb | 894964b5aa6f09ac31f8a0550052ef162f75c08565a0af8cb413fbbee3940c8d |
| results/lf_votes.csv | ad5606b06f32f3c74e540fce6dff06294fe321b9cb1d6367ff6a24967446c110 | cd3df10ad2b520129e60f48a103d96fd74aefc5eaec126aed94592b84d4c30f3 |
| Snorkel/weak_labels.csv | 6d885254ad2c3f160aad2b7d21b51d5448018758a885748c2f182cedac34a512 | 156a7d708a591e1144f844939813f0d78bfbe723555729427e144159441e6613 |

</details>
