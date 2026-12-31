# CMSB → EDOS 对残差消融的影响

多数票直接迁移时，移除残差引导组在 14 个方向的平均全量 Macro-F1 为 34.56%，完整方法为 31.37%。移除残差组逐方向 6 胜 8 负。只去掉 CMSB → EDOS 这一个方向，两组均值分别为 33.28% 和 33.17%，相差 0.11 个百分点。主表保留全部方向。

## 逐条投票复核

在这 4,000 条测试文本中，3,030 条为非歧视类，970 条为歧视类。移除残差组的 [lf_nonsexist_no_gender_cues](../no_residual/cmsb_en/versions/v5/lfs.py#L263) 在没有匹配其性别词和特定表达时投非歧视票。该规则在目标测试集投了 1,878 票，准确率为 90.84%，见[规则诊断](../no_residual/transfer/reverse/CMSB_to_EDOS/versions/v1/results/lf_quality.csv)。

| 规则集合 | 测试输出数 | 覆盖率 | 全量 Macro-F1 |
|---|---:|---:|---:|
| [完整方法](full_transfer/reverse/CMSB_to_EDOS/report.md) | 193 | 4.83% | 8.03% |
| [移除残差引导](../no_residual/transfer/reverse/CMSB_to_EDOS/report.md) | 2,551 | 63.78% | 51.14% |
| 移除残差组再撤去上述一列投票 | 712 | 17.80% | 18.82% |

在[归档投票矩阵](../no_residual/transfer/reverse/CMSB_to_EDOS/versions/v1/results/lf_votes.csv)中撤去这一列，固定其他列重算多数票，非歧视类正确数从 1,760 降至 88，歧视类正确数从 247 变为 248。可见这条规则主要扩展了非歧视类的覆盖。它在这个目标集上有效，但文本不含显式性别词仍可能存在隐含歧视。

这个对照只解释已生成的规则集合。两组的模型生成轨迹不同，且移除残差引导也改变了样例抽取、聚类和词项提示。不能由此推断随机抽样一定优于残差引导。
