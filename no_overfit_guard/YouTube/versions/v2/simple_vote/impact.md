# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 713 | 67 |
| LF 覆盖 | 464 → 898 | 37 → 79 |
| LF 新增 / 丢失覆盖 | 434 / 0 | 42 / 0 |
| 聚合输出 | 463 → 892 | 37 → 78 |
| 新增 / 丢失输出 | 430 / 1 | 42 / 1 |
| 预测变化样本 | 431 | 43 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 8 | 0 → 1 |
| 概率变化样本 | 432 | 43 |
| 最大概率差的均值 | 0.127817 | 0.179167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 64.17% |
| 全量 Macro-F1 | 45.91% | 77.81% |

验证集：修复 42 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_praise | 305 | 40 |
| lf_checkout_solicit | 399 | 23 |
| lf_promo_listing_repeat | 19 | 5 |
| lf_address_praise | 7 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f148bb39a783c83ce07d35569a7cccadf869ccc088dc2cf048524121404c1c39 | 8c6cabb00028d9339be3a4bb65e076480339e6b4a9d7d2ca14accb638997b486 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 70faea0b285414228e26ce345077ddbbfbd9508e077b5d2e1391f18d207a1591 |
| simple_vote/weak_labels.csv | be62ffc70dd09a359854369e1eb99dadbdc101b37f941d47faaba53e4af66b2f | 685d5a0f78f9ea971d38986e9a4dd5ab7f26953fc550d85c9841ec513582e174 |

</details>
