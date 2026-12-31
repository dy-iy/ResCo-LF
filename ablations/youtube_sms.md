# 为什么移除抗过拟合组在 YouTube → SMS 上升幅很大？

在同一批 500 条测试短信上，[完整方法](full_transfer/reverse/YouTube_to_SMS/report.md)的多数票全量 Macro-F1 为 20.09%，[移除抗过拟合组](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/report.md)为 69.60%。两次生成得到的规则集合并不相同。

## 固定这一组的规则，撤去两条新增规则的投票

取移除抗过拟合组的 [YouTube v5 脚本](../no_overfit_guard/YouTube/versions/v5/lfs.py) 和 [SMS 投票矩阵](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/versions/v1/results/lf_votes.csv)，仅在测试行逐次去掉指定列，其他列完全不变。忽略弃权，平票仍弃权。下表中的正确数均以测试集原始标签核对。

| 保留的规则 | 正常类正确 / 预测数 | 垃圾类正确 / 预测数 | 全量 Macro-F1 |
|---|---:|---:|---:|
| 全部 23 条 | 202 / 203 | 42 / 44 | 69.60% |
| 去掉短文本规则 | 51 / 52 | 42 / 44 | 48.35% |
| 去掉商业数字规则 | 202 / 203 | 8 / 9 | 42.29% |
| 同时去掉这两条 | 51 / 52 | 8 / 9 | 21.04% |

短文本规则 `lf_short_benign_no_promo` 将符合长度和词数限制、没有链接、数字及推广提示的评论判为正常。商业数字规则 `lf_commercial_numeric_solicit` 识别长数字串、价格和获利邀请。[逐条诊断](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/versions/v1/results/lf_quality.csv)中，两条规则分别在 160 条和 37 条测试短信上投票，单独投票准确率分别为 100% 和 97.30%。

## 能否归因于放宽命中门槛？

[第四轮候选记录](../no_overfit_guard/YouTube/versions/v5/results/compile_report.json)显示，这两条规则分别在源训练集命中 372 和 94 条，均能通过原有训练命中门槛。这一轮只有 `lf_obfuscated_or_spaced_url` 会被原门槛拦截，它在目标测试集没有投票。两条新增规则可以解释这份脚本在短信上取得高分的原因。仅靠这一次生成，无法把提升单独归因于取消某项筛选。该分析为事后诊断，没有用于重新选版或调参。
