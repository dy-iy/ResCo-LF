# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17227 | 2301 |
| LF 覆盖 | 41525 → 48156 | 4993 → 5876 |
| LF 新增 / 丢失覆盖 | 6631 / 0 | 883 / 0 |
| 聚合输出 | 40359 → 46834 | 4871 → 5737 |
| 新增 / 丢失输出 | 6921 / 446 | 920 / 54 |
| 预测变化样本 | 7367 | 974 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1571 → 2106 | 153 → 220 |
| 概率变化样本 | 7562 | 996 |
| 最大概率差的均值 | 0.054869 | 0.058342 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.95% | 43.87% |
| 全量 Macro-F1 | 51.97% | 58.88% |

验证集：修复 855 · 退化 25 · 新增误标 65


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_score_game | 3276 | 604 |
| lf_world_intl_report | 6344 | 716 |
| lf_biz_corp_deal | 2219 | 319 |
| lf_tech_telecom_platform | 4920 | 520 |
| lf_biz_retail_holiday | 616 | 149 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f63adb06ef4934559ab9e220f54c4b861fcc6a749450e90fed652f931166c17c | d625593e6c23b59da882e0615ef62834b2129e5d84798a568e5c891020581243 |
| results/lf_votes.csv | b928d3b65447bbfbdd5da7200348bc4de76ada7c387f9a001b2ef3530ca9b320 | c153ae047a5a23f0ada225104493fecc6b4c3bbbee7061877121e5312f83223a |
| simple_vote/weak_labels.csv | a60ff1c29ad50c105a228ca5757641d4441919f985bee9ef60d426eb88ba7e62 | f92105f15f5487f5cb84bd5ed4bb8f6d04cd595977b5bc7fa9c673b4ee2b2074 |

</details>
