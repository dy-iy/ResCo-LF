# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准非垃圾闲聊、提问与赠品卡/短链垃圾，覆盖两类；PrecisionSurgeon: 收紧特征提问与好评守卫，删除低质频道推广LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_feature_question` | PrecisionSurgeon | 加链接/推广词守卫，防含价格速度的广告误升非垃圾 |
| 新增 | `lf_shortlink_signup_scam` | CoverageSynthesizer | 短链或分步注册码结构投垃圾类 |
| 新增 | `lf_giftcard_voucher_spam` | CoverageSynthesizer | 扩大赠品卡/积分/代金券类垃圾覆盖 |
| 新增 | `lf_slang_reaction_short` | CoverageSynthesizer | 覆盖短片式俚语反应与吐槽，无促销词投0 |
| 新增 | `lf_casual_opinion_lex` | CoverageSynthesizer | 覆盖非垃圾口语评价，排除促销词后投0 |
