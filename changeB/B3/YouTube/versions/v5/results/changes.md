# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准spam残差：订阅点赞互推、短链跳转、标价商品广告、频道招揽、促销CTA密度

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_promo_cta_density_spam` | CoverageSynthesizer | 多促销线索计数+文本后段CTA加权，覆盖长引流文 |
| 新增 | `lf_shortlink_redirect_spam` | CoverageSynthesizer | adf.ly/短链跳转与去空格混淆链接，覆盖短链簇 |
| 新增 | `lf_priced_product_ad_spam` | CoverageSynthesizer | 货币价格+数码商品/交易词或域名，覆盖商品广告簇 |
