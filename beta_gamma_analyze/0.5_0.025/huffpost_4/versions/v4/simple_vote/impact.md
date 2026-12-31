# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2127 | 311 |
| LF 覆盖 | 5347 → 6212 | 757 → 887 |
| LF 新增 / 丢失覆盖 | 865 / 0 | 130 / 0 |
| 聚合输出 | 5192 → 5993 | 738 → 853 |
| 新增 / 丢失输出 | 901 / 100 | 132 / 17 |
| 预测变化样本 | 1002 | 150 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 212 → 354 | 29 → 51 |
| 概率变化样本 | 1064 | 161 |
| 最大概率差的均值 | 0.054446 | 0.057309 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.12% | 41.87% |
| 全量 Macro-F1 | 50.30% | 57.28% |

验证集：修复 117 · 退化 10 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_foreign_politics | 609 | 88 |
| lf_tech_social_cyber_lex | 393 | 63 |
| lf_business_career_economy_lex | 995 | 141 |
| lf_world_global_signal_lex | 196 | 36 |
| lf_world_casualty_authority | 168 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d3826daaf367287120c270aa540e249bc69f7b9a8525994f868fd86444106bd5 | 622c5fdc1fcb4c4f0a9da385df6f61e5d5f8cccd7e840d506f765742fd3464cb |
| results/lf_votes.csv | da880fa783467f15ef2cf55f06917fc5d1f938796271e391ce1b65f6c44d24b4 | 95b208ef159719d037794dc6af86183e793c239dd597b6163e4a0f98cfb16dbd |
| simple_vote/weak_labels.csv | ea608bbaedce1d6eb0c39346345f648e34446db51f7a89bf73d702381dc704f0 | 8cf132eceea62149dbfadfa66c09cbe0855960a042916f9db04b5435eebc9b35 |

</details>
