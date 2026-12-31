# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 2111 | 325 |
| LF 覆盖 | 2415 → 4286 | 341 → 633 |
| LF 新增 / 丢失覆盖 | 1882 / 11 | 295 / 3 |
| 聚合输出 | 2409 → 4255 | 340 → 631 |
| 新增 / 丢失输出 | 1870 / 24 | 295 / 4 |
| 预测变化样本 | 1895 | 299 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 38 | 1 → 3 |
| 概率变化样本 | 1900 | 300 |
| 最大概率差的均值 | 0.067798 | 0.074875 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.20% | 28.35% |
| 全量 Macro-F1 | 32.24% | 43.69% |

验证集：修复 244 · 退化 1 · 新增误标 51


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gender_roles | 3 | 0 |
| lf_not_sexist_url_gender_no_insult | 11 | 4 |
| lf_ns_profanity_no_gender_target | 1897 | 288 |
| lf_sx_women_commodity_cynicism | 105 | 13 |
| lf_sx_all_women_negative_pred | 54 | 16 |
| lf_ns_first_person_female | 72 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8b2bd8e5babd259ef9aa24331d46c48d4a48ca44314e30b0fd725c4ded7d2fa8 | e94a86af78999886ad8e8686d8fe0c3158b4b82c2e62c40da12fd38e59d69bcc |
| results/lf_votes.csv | f62f5535a4a2e71de482558ac9b9fe5413dab18b9cd1459e8b15d75e90bc2992 | 4737bc10a78d54910c99db3f44c7557c2ffc2213484658d6463bbc8820278dd8 |
| simple_vote/weak_labels.csv | 8cfa3631cc77d963da64e8dfb1af9a87375c911a5a974ea8e36d347618038d49 | 1f5ec91f3c11ec713a1d581cf17ef342f09b3cdbf80fef88edae00f6494d0e15 |

</details>
