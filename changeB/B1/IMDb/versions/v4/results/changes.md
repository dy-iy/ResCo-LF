# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖负面失望/工艺/直斥残差与正面情感/强赞残差，主用词典平衡与尾部加权。；PrecisionSurgeon: 修复尾段词权重、推荐触发过宽与负向词典否定遗漏

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_disappointment_tail` | CoverageSynthesizer | 负面失望/无聊/浪费词净分，后半段加权，覆盖负面残差簇。 |
