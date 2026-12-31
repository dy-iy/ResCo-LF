# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮聚焦spam三类残差：价格目录、短链混淆、点名推广，并补充裸链接与促销词净分候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_obfuscated_link_spam` | CoverageSynthesizer | 瞄准spam短链混淆残差：短域/删除空格/HTML锚点。 |
| 新增 | `lf_checkout_named_plug_spam` | CoverageSynthesizer | 瞄准spam点名推广残差：短句check out+大写专名。 |
| 新增 | `lf_promo_lexicon_net_spam` | CoverageSynthesizer | 语篇净分：促销多线索且无欣赏词才判spam。 |
