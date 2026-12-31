# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 残差覆盖：spam 的 check-out/subscribe 引流与重复标记推广，ham 的短评夸赞；用 pattern、structural、lexicon_balance 互补。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_praise` | CoverageSynthesizer | ham：短文本只含夸赞词且无引流页面线索，覆盖 praise 残差簇 |
| 新增 | `lf_checkout_solicit` | CoverageSynthesizer | spam：check out/my music/our channel 等引流短语与媒体词结合 |
| 新增 | `lf_promo_listing_repeat` | CoverageSynthesizer | spam：价格促销清单/重复粘贴语段/星号轰炸+引流词 |
| 新增 | `lf_address_praise` | CoverageSynthesizer | ham：主语+is/u are+正面称誉的短句，覆盖对表演者直接评价 |
