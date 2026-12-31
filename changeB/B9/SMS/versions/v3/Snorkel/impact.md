# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1487 | 158 |
| LF 覆盖 | 1609 → 2403 | 193 → 271 |
| LF 新增 / 丢失覆盖 | 794 / 0 | 78 / 0 |
| 聚合输出 | 1609 → 2403 | 193 → 271 |
| 新增 / 丢失输出 | 794 / 0 | 78 / 0 |
| 预测变化样本 | 843 | 87 |
| 类别翻转 | 49 | 9 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 2180 | 247 |
| 最大概率差的均值 | 0.030113 | 0.030892 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 49.40% |
| 全量 Macro-F1 | 48.78% | 65.47% |

验证集：修复 87 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_short_personal_note | 937 | 98 |
| lf_ham_placeholder_redacted | 172 | 19 |
| lf_ham_chat_lexicon | 471 | 48 |
| lf_ham_affection_apology | 288 | 24 |
| lf_spam_charge_notice | 115 | 14 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | a7666d9dd79a65de9fe07f5a545dbcaeca259ff0cad8383b0b29f6e11ecb10fb |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | ad5606b06f32f3c74e540fce6dff06294fe321b9cb1d6367ff6a24967446c110 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 6d885254ad2c3f160aad2b7d21b51d5448018758a885748c2f182cedac34a512 |

</details>
