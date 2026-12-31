# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 161 | 15 |
| LF 覆盖 | 913 → 939 | 80 → 88 |
| LF 新增 / 丢失覆盖 | 26 / 0 | 8 / 0 |
| 聚合输出 | 910 → 935 | 79 → 86 |
| 新增 / 丢失输出 | 26 / 1 | 8 / 1 |
| 预测变化样本 | 27 | 9 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 5 | 1 → 2 |
| 概率变化样本 | 27 | 9 |
| 最大概率差的均值 | 0.008007 | 0.037500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.00% | 70.83% |
| 全量 Macro-F1 | 78.38% | 82.58% |

验证集：修复 8 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_checkout_search_redirect | 11 | 3 |
| lf_channel_redirect_cue | 134 | 8 |
| lf_years_song_reflection_ham | 20 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fe06869b191d2ae33b7e53d09895d4ee5809c722fe2096ddf166b69ef36da511 | 760d466b3725d1c5cb17b1fc7b030d0fa125bdf08b99b627e1b8db7330828cf4 |
| results/lf_votes.csv | 4f24c9bd31fda24187d00120dbb63fbbe142b3288d3cf5517ea9e6bede5e6843 | 445ff76ecd6a5cc82c5dde102ebb3e3e5c85ae795a7d2534e4cf1b36fb4a791b |
| simple_vote/weak_labels.csv | f89967bba689200aaba9469ce3f10e8e72eb214258c9c0862f02be8d8cb0656c | 46c15b4f46e2280618f1fbac7585e7a99e18fb4426352df12a846ce571aa06e0 |

</details>
