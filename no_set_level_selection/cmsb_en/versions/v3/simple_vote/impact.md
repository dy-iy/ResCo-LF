# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 205 | 33 |
| LF 覆盖 | 578 → 726 | 75 → 93 |
| LF 新增 / 丢失覆盖 | 154 / 6 | 23 / 5 |
| 聚合输出 | 566 → 710 | 74 → 92 |
| 新增 / 丢失输出 | 158 / 14 | 24 / 6 |
| 预测变化样本 | 172 | 31 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 13 → 19 | 1 → 1 |
| 概率变化样本 | 176 | 31 |
| 最大概率差的均值 | 0.047906 | 0.061538 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.23% | 32.31% |
| 全量 Macro-F1 | 37.20% | 47.18% |

验证集：修复 22 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_url_report | 7 | 3 |
| lf_nonsexist_womensday_tag | 5 | 4 |
| lf_nonsexist_mkr_topic | 117 | 16 |
| lf_sexist_female_condition | 71 | 10 |
| lf_sexist_gender_inferiority | 13 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4fd0ea28879bd78971ead96cd9a352a9dbcbcd61f2a482358ea5758707ab9234 | 063a0595d6d638669adcbcabf535b2d4bc1e68a426573736d6b390103bb92db9 |
| results/lf_votes.csv | 33142bec8b30af3474c6eab56842bf31efbad7bb9f083470cd06448af353a5d8 | 4ea84bedf52026ae2dfc14947bbaf619ec738f47d1cb94a659f76b00c1f9fbee |
| simple_vote/weak_labels.csv | 159647dc73f4f3d114a89b7dd5c07a0cafb3fae003dbeb28eb41a22c6c5f3118 | 7803cf110cfd617e5c44277ad7b0f8b32048ebc072ca11efc30d4a8555375cbf |

</details>
