# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17475 | 1865 |
| LF 覆盖 | 48156 → 54479 | 5876 → 6668 |
| LF 新增 / 丢失覆盖 | 6323 / 0 | 792 / 0 |
| 聚合输出 | 46834 → 52789 | 5737 → 6488 |
| 新增 / 丢失输出 | 6937 / 982 | 839 / 88 |
| 预测变化样本 | 7937 | 929 |
| 类别翻转 | 18 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2106 → 3383 | 220 → 330 |
| 概率变化样本 | 8666 | 1005 |
| 最大概率差的均值 | 0.056827 | 0.054764 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.87% | 49.29% |
| 全量 Macro-F1 | 58.88% | 63.91% |

验证集：修复 702 · 退化 51 · 新增误标 139


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_biz_lex_net | 14079 | 1448 |
| lf_world_casualty_official | 1705 | 188 |
| lf_tech_copyright_file | 656 | 122 |
| lf_biz_fin_distress | 847 | 92 |
| lf_biz_macro_indicator | 1821 | 224 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d625593e6c23b59da882e0615ef62834b2129e5d84798a568e5c891020581243 | ac36139808b5781fe69458660ffa21e536e25f2e4e6dacd9ce783e92a1683d31 |
| results/lf_votes.csv | c153ae047a5a23f0ada225104493fecc6b4c3bbbee7061877121e5312f83223a | a16be0f29f18fbde83dfaea1dff7c98f85c466f29f3da2c11083bb95f78e3143 |
| simple_vote/weak_labels.csv | f92105f15f5487f5cb84bd5ed4bb8f6d04cd595977b5bc7fa9c673b4ee2b2074 | 9f151278bef1a7eac5d86856fe280f0499427a2efba66ecf428ad8f7c898ef67 |

</details>
