# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1433 | 202 |
| LF 覆盖 | 4691 → 5312 | 704 → 782 |
| LF 新增 / 丢失覆盖 | 621 / 0 | 78 / 0 |
| 聚合输出 | 4553 → 5132 | 688 → 762 |
| 新增 / 丢失输出 | 644 / 65 | 83 / 9 |
| 预测变化样本 | 709 | 92 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 174 → 242 | 26 → 35 |
| 概率变化样本 | 719 | 96 |
| 最大概率差的均值 | 0.038531 | 0.034398 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.66% | 37.36% |
| 全量 Macro-F1 | 47.88% | 52.83% |

验证集：修复 75 · 退化 6 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_intl_actor | 432 | 59 |
| lf_business_labor_work | 336 | 49 |
| lf_world_incident_casualty | 128 | 16 |
| lf_scitech_origin_nature | 358 | 54 |
| lf_business_money_career | 231 | 31 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c8de12946d78702c00f8725d346324b56971306d40545c7988fe002ee9e5fe32 | bf94350ab02986ba5dd504f89fa365eb906631e56b4b057d4893ba0cccce219e |
| results/lf_votes.csv | 64a918bce4d96f77dfdb1ba18f35d7432d5490aa31abee0bf156d62bdac3ab61 | 726dc1f50be8dc91951f2cc10535bda5dc4936888a91b59d056625b7507a5383 |
| simple_vote/weak_labels.csv | 114540d87b98bff61842f55fd0cac20caad0bd39e5d04348a3cc39288547b413 | c44eefef28d2016b02efd973d5bea6809e758aeae2f8c60fd6c428be79d666b1 |

</details>
