# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 3200 | 488 |
| LF 覆盖 | 1978 → 4669 | 289 → 710 |
| LF 新增 / 丢失覆盖 | 2691 / 0 | 421 / 0 |
| 聚合输出 | 1965 → 4614 | 288 → 703 |
| 新增 / 丢失输出 | 2692 / 43 | 421 / 6 |
| 预测变化样本 | 2735 | 427 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 64 | 1 → 7 |
| 概率变化样本 | 2741 | 427 |
| 最大概率差的均值 | 0.097774 | 0.106750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.45% | 31.00% |
| 全量 Macro-F1 | 23.12% | 41.58% |

验证集：修复 356 · 退化 5 · 新增误标 65


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_sexist_female_slur_phrase | 404 | 57 |
| lf_new_not_sexist_general_profanity_no_slur | 2003 | 299 |
| lf_new_not_sexist_political_hashtag_discourse | 835 | 133 |
| lf_new_sexist_demeaning_womanhood | 33 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 263a0dab6d9bab9b5deffca4fceeb4f3aeef40e1454bee2cefa5c51c0e162dfa | 298c25ff5052d4d7a955f251c2e2abde0aa325f583fa80ed56944f10ec3e5f59 |
| results/lf_votes.csv | 48f5807387b384e4d005ca13debc9f036ddf1e53795d4d7d49d6a1e4426cdaab | 7e99418c99c3046be1467ef300a35d07be3ff3c3300c70e86deabff8833b69af |
| simple_vote/weak_labels.csv | 07275e24d2a40e64ad1c3f90552a4fbd74279f1a369b2f78c02c7ed5c3a754a6 | b34d2513fc0580567f8eff38bdf6a5cf984d0451042635c5cfff06b55acf17cf |

</details>
