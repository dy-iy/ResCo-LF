# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1050 | 120 |
| LF 覆盖 | 1609 → 2209 | 193 → 261 |
| LF 新增 / 丢失覆盖 | 600 / 0 | 68 / 0 |
| 聚合输出 | 1609 → 2209 | 193 → 261 |
| 新增 / 丢失输出 | 600 / 0 | 68 / 0 |
| 预测变化样本 | 626 | 71 |
| 类别翻转 | 26 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 1979 | 236 |
| 最大概率差的均值 | 0.025360 | 0.027910 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 46.20% |
| 全量 Macro-F1 | 48.78% | 61.76% |

验证集：修复 71 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ok_got_status_ham | 448 | 57 |
| lf_spam_meta_notice | 111 | 14 |
| lf_placeholder_token_ham | 196 | 21 |
| lf_informal_code_ham | 143 | 21 |
| lf_greeting_personal_ham | 226 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | d762571a6b4d93ea3fce931b4f7ac787c00f30610cd013768ee9e3e5286c4c9d |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | d0c8c9d2f6ad747fcbd362a6044b11ae5a863216c1943201a050f0f895b850b5 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 267ac9d226ac3d8a8dc2b4ae08449b6db21e9d8337ab9f60b216bb2b04714cb9 |

</details>
