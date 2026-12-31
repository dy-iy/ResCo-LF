# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 209 | 76 |
| LF 覆盖 | 671 → 712 | 232 → 240 |
| LF 新增 / 丢失覆盖 | 52 / 11 | 11 / 3 |
| 聚合输出 | 666 → 708 | 230 → 239 |
| 新增 / 丢失输出 | 55 / 13 | 13 / 4 |
| 预测变化样本 | 69 | 17 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 8 | 9 → 5 |
| 概率变化样本 | 83 | 24 |
| 最大概率差的均值 | 0.030812 | 0.033766 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 73.70% | 77.27% |
| 全量 Macro-F1 | 84.69% | 87.12% |

验证集：修复 13 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_discussion_banter_lexicon | 47 | 15 |
| lf_multi_speaker_ticker_dialogue | 129 | 50 |
| lf_creator_analysis_echo | 2 | 2 |
| lf_skeptic_hype_balance | 15 | 6 |
| lf_coin_allocation_chatter | 84 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e200c3cd3915bbca6f9c53f28fb0abea592ab1a87338e914d846dea037256dc5 | f3da0331fb481c59ddf65ebc907a992bb17ab2e7c3cf2462586d32bc689c3ced |
| results/lf_votes.csv | d1c82d26ff2ba34148cbad09f29cf58344c808d9f8c7fd656500d28587802c93 | d41aa89b2fd129b4ceb259a7174b27603345e18cd3a253eb16b529dc860111aa |
| simple_vote/weak_labels.csv | 839db1e6805d3926709a97d0763ca66e2663ea56fbb9ac97c28c8191716d28ce | 634533f14c9c0ef74b8ac8dcac42a072304f5563375cd6b601f8a7c5f93b1a65 |

</details>
