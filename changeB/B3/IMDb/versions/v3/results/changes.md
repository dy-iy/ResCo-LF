# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 聚焦负面残差：混合净极性、短语否定、工艺评价、第一人称反应；正面补充赞扬净极性。；PrecisionSurgeon: 收紧尾部/推荐类LF边界：扩展否定窗口、排除条件式推荐、加入正向守卫；三个LF的delete_delta均<0，因此只做修改、不删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_mixed_balance` | CoverageSynthesizer | 负面混合净极性，转折后与尾段加权，覆盖失望/无聊类。 |
| 新增 | `lf_pos_praise_balance` | CoverageSynthesizer | 正面赞扬净极性，尾段转折加权，覆盖好评句。 |
| 新增 | `lf_neg_craft_balance` | CoverageSynthesizer | 负面工艺评价：情节表演等邻近负面词，尾段加权。 |
