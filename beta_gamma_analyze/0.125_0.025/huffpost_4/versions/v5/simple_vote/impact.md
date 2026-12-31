# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1983 | 270 |
| LF 覆盖 | 6937 → 7266 | 1006 → 1052 |
| LF 新增 / 丢失覆盖 | 341 / 12 | 47 / 1 |
| 聚合输出 | 6568 → 6891 | 956 → 998 |
| 新增 / 丢失输出 | 400 / 77 | 53 / 11 |
| 预测变化样本 | 477 | 64 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 594 → 657 | 91 → 103 |
| 概率变化样本 | 561 | 84 |
| 最大概率差的均值 | 0.023825 | 0.023349 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.38% | 48.36% |
| 全量 Macro-F1 | 61.71% | 63.40% |

验证集：修复 44 · 退化 7 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy | 171 | 23 |
| lf_sci_nature_space_balance_lex | 918 | 117 |
| lf_sports_highlight_video_struct | 199 | 22 |
| lf_biz_career_balance_lex | 372 | 60 |
| lf_world_outbreak_crisis_balance_lex | 391 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1e0ea7f69d38e8e495883ece0f8c5e6722afe71df3e464ac437bda4caa6f456c | e22108a6ec3ed00a48e41abff8ad437ca7163134e521aa253efee77355c671ee |
| results/lf_votes.csv | 0b84b05c0b02c456427401a5265ef68b18ae19b385cc40aa1bbd5a0918b63f17 | e3e8502e289c278c4c2babeb5623c8caa749fe819adf098fbaff6e1412074314 |
| simple_vote/weak_labels.csv | 4784ba1ed00815cd466faea8d07377005626b4e5454b5e88d56af0241f909143 | a997e0d03906d813ce396727ef3168861c6972170ed1d706f6a1ee1040075c10 |

</details>
