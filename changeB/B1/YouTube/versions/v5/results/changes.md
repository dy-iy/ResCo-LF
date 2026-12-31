# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 覆盖短文本情感/时间怀旧ham与裸链、订阅、搜索引流spam残差；PrecisionSurgeon: 收紧lf_video_opinion推广守卫，覆盖“check it”“sub me”“like this comment”等泛化模式；同时提供删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_affection_ham` | CoverageSynthesizer | 短文本喜爱/歉意反应，排除推广后判ham |
