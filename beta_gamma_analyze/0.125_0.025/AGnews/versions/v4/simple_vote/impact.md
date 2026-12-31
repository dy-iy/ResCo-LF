# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17555 | 2089 |
| LF 覆盖 | 46775 → 52700 | 5764 → 6512 |
| LF 新增 / 丢失覆盖 | 5925 / 0 | 748 / 0 |
| 聚合输出 | 45083 → 50940 | 5572 → 6317 |
| 新增 / 丢失输出 | 6496 / 639 | 809 / 64 |
| 预测变化样本 | 7379 | 901 |
| 类别翻转 | 244 | 28 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2620 → 3699 | 252 → 356 |
| 概率变化样本 | 8147 | 954 |
| 最大概率差的均值 | 0.053355 | 0.052418 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.87% | 47.70% |
| 全量 Macro-F1 | 56.95% | 62.48% |

验证集：修复 736 · 退化 36 · 新增误标 101


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_league_context | 3681 | 633 |
| lf_tech_digital_media_context | 4483 | 571 |
| lf_biz_money_signal_guard | 6431 | 668 |
| lf_biz_market_flow | 4240 | 359 |
| lf_biz_corp_finance_context | 4468 | 423 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b07511346f59f0ac268434337f66d073567194e0d2009bcccfdd814ca35e0617 | 4cb416fe7f2cd081e4d2da891c2cec8514f418c59af2ce3efa9a21f85a34c781 |
| results/lf_votes.csv | 37f12d0a1870a5d2d99640aac648a45ba9ca4ad21761ced46ca25e959af27599 | 1ec73a5adb35a81acf06a8e7c0b7a21f19ff0488f2f38d0434b56c1c62de91bc |
| simple_vote/weak_labels.csv | ffc886ec9f26add64fe6cbc879fa766a9f8a11bd33286552f0333d9babf8c176 | 9a8cba3f7684da5f327baf8e3d3fdde7976c00e382af96f9cb4c668afed725c3 |

</details>
