# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 336 | 38 |
| LF 覆盖 | 864 → 877 | 73 → 82 |
| LF 新增 / 丢失覆盖 | 45 / 32 | 9 / 0 |
| 聚合输出 | 863 → 855 | 72 → 81 |
| 新增 / 丢失输出 | 46 / 54 | 9 / 0 |
| 预测变化样本 | 106 | 10 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 23 | 1 → 1 |
| 概率变化样本 | 106 | 10 |
| 最大概率差的均值 | 0.033017 | 0.045833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 66.67% |
| 全量 Macro-F1 | 72.62% | 79.37% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_checkout_cta_spam | 129 | 9 |
| lf_anniversary_reflection_ham | 10 | 3 |
| lf_like_begging_spam | 48 | 7 |
| lf_short_pure_interjection_ham | 37 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 737b5335bb62e3cb02d8a91a7109c9e0ca503aad8aac45696e9103f1aeffa428 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | a2ad520d535e5dc421222c610d7684507819d2ae48f5c9d6c2d07b321fe8bcd2 |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | 62bc87b08c24de97c8d4e3aa33f1b1c4b808ed38680a2987a310f7102f3997fe |

</details>
