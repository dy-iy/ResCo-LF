# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 428 | 143 |
| LF 覆盖 | 927 → 942 | 268 → 276 |
| LF 新增 / 丢失覆盖 | 33 / 18 | 10 / 2 |
| 聚合输出 | 927 → 942 | 268 → 276 |
| 新增 / 丢失输出 | 33 / 18 | 10 / 2 |
| 预测变化样本 | 67 | 14 |
| 类别翻转 | 16 | 2 |
| 投票未变但聚合预测变化 | 7 | 1 |
| LF 冲突 | 19 → 20 | 4 → 4 |
| 概率变化样本 | 690 | 164 |
| 最大概率差的均值 | 0.043265 | 0.035819 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.74% | 87.66% |
| 全量 Macro-F1 | 90.46% | 92.61% |

验证集：修复 10 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_banter_no_solicit_balance | 133 | 50 |
| lf_testimonial_solicit_balance | 265 | 85 |
| lf_multispeaker_pitch_balance | 129 | 48 |
| lf_telegram_handle_testimonial | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d98684300a63597de92fd583ad56332c7f369cbb93f87846a2c8a024606b0a0c | 2ff16151aad1804f27e08a3bdfef3ffe3f447cb56f3436d1e70000cbe6b23b8d |
| results/lf_votes.csv | dd0036ad8958b33cc8c7825530956157536422172c420de7fb53b01a42461bb0 | 1a12b8a547a51e46888301dc04e36041b1a64ed71e23ef57a4633f0b84babed3 |
| Snorkel/weak_labels.csv | 17d55ad23a481135fb81799ffe7661230d650fdc60928be1bd68167be110ae11 | 68182ab1c2b2c9c9c448b72962fee6cbb9a1a01074b1fd06e004e13544b82d02 |

</details>
