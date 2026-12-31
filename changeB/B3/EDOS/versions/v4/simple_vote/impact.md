# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 233 | 52 |
| LF 覆盖 | 1872 → 2060 | 276 → 313 |
| LF 新增 / 丢失覆盖 | 199 / 11 | 42 / 5 |
| 聚合输出 | 1861 → 2044 | 275 → 311 |
| 新增 / 丢失输出 | 200 / 17 | 42 / 6 |
| 预测变化样本 | 217 | 48 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 17 | 1 → 2 |
| 概率变化样本 | 217 | 48 |
| 最大概率差的均值 | 0.007726 | 0.012000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.60% | 14.10% |
| 全量 Macro-F1 | 22.54% | 24.27% |

验证集：修复 32 · 退化 2 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 11 | 5 |
| lf_nonsexist_dating_advice | 172 | 35 |
| lf_sexist_violence_threat_to_women | 50 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7e24cf2073f6afa7bbfa6ff8429025142a5721a78c6bd8ab58dc0fd267bb54b8 | d509dc10691db51bcb366509c030d5e062e66f5a61971fe7360ac9725ac61bb8 |
| results/lf_votes.csv | 226b6ec104876624033ee1fd32c53896bfc24fd8795b0d81b5c3d5d2c90adfa2 | 3f70f4434abb9eb8e835298ce208c203d678c58fb56a6894b03104e1d73402d4 |
| simple_vote/weak_labels.csv | 3ef43347dbce18c325acbd4f6cdc8c06ff73494d9e22a42fff705a41bc624f45 | a761000b8378562045b6c5854084b35dcc9e4dba5cee92bf714558268860c017 |

</details>
