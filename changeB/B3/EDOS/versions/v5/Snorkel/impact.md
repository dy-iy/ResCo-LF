# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1324 | 208 |
| LF 覆盖 | 2060 → 3284 | 313 → 508 |
| LF 新增 / 丢失覆盖 | 1224 / 0 | 195 / 0 |
| 聚合输出 | 2060 → 3284 | 313 → 508 |
| 新增 / 丢失输出 | 1224 / 0 | 195 / 0 |
| 预测变化样本 | 1252 | 200 |
| 类别翻转 | 28 | 5 |
| 投票未变但聚合预测变化 | 8 | 3 |
| LF 冲突 | 17 → 32 | 2 → 3 |
| 概率变化样本 | 3284 | 508 |
| 最大概率差的均值 | 0.020309 | 0.022026 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.25% | 20.90% |
| 全量 Macro-F1 | 15.25% | 23.38% |

验证集：修复 173 · 退化 0 · 新增误标 27


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_untargeted_profanity | 1221 | 192 |
| lf_sexist_incel_chad_ideology | 89 | 13 |
| lf_sexist_dehumanizing_woman_framing | 15 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 18746b7ce2953ae4b5f1f5ba780f35120dad9fac0b9242a7f8b1b2b864d67117 | da88055ac894e3812990698a019b36bf313942839bc5571e9cd0839c9147b01e |
| results/lf_votes.csv | 3f70f4434abb9eb8e835298ce208c203d678c58fb56a6894b03104e1d73402d4 | 0aa34ffee0645b5ca262fd53f438d129a39e807873679b44543cb3dbd75b9cbf |
| Snorkel/weak_labels.csv | 3f2060552acf9ad9830ff44ccfb8f452a90a8dafc66324ddf6485ecbf878fcd5 | 7f833b89deb0af740356c461add9d176da2540083ad6aa5fa77ef17eef15dfb8 |

</details>
