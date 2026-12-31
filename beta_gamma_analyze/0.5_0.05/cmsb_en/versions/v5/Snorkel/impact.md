# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 104 | 21 |
| LF 覆盖 | 691 → 716 | 97 → 107 |
| LF 新增 / 丢失覆盖 | 38 / 13 | 14 / 4 |
| 聚合输出 | 691 → 716 | 97 → 107 |
| 新增 / 丢失输出 | 38 / 13 | 14 / 4 |
| 预测变化样本 | 52 | 18 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 13 | 0 → 0 |
| 概率变化样本 | 644 | 101 |
| 最大概率差的均值 | 0.014950 | 0.026804 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.77% | 35.00% |
| 全量 Macro-F1 | 44.79% | 49.56% |

验证集：修复 14 · 退化 3 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_reality_tv_banter | 15 | 4 |
| lf_new_sexist_female_aversion_refusal | 55 | 10 |
| lf_new_sexist_role_policing_v2 | 29 | 5 |
| lf_new_sexist_essentialist_role | 5 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 762be3ee2133e74283d4ae2244c5e2d9952dc736f0caff383de641f5f9b5538a | 95379d77477591db0e601818ea1d04690972004b91ec3e73f3df712450d8e066 |
| results/lf_votes.csv | d6f1268fea0fa2bd073437ce5b1bfa72fe943d4d29fc5c169935a117cdb5929e | 7ba4728eed45a83d39bc26602064e9ba5e73991b9d31130dbfa82911ab6b48b3 |
| Snorkel/weak_labels.csv | 3d5b0c9675ff0abf4942e9f15453be5ac5e0d31be70172bd5d489f7ead802572 | b316a1659213038a996b20c0975e830d784e3545063bf4cf6d100992f919720d |

</details>
