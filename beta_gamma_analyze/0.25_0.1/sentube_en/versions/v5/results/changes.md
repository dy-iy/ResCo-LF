# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 瞄准non-spam车辆设备讨论与短反应残差，兼顾价格列表spam；混合模式/结构/极性范式

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_price_listing_spam` | CoverageSynthesizer | 价格数字+网站/折扣码/限时抢购等售卖漏斗→spam |
| 新增 | `lf_short_emphasis_reaction` | CoverageSynthesizer | 短文本情绪/疑问强调反应且无推广链接→non-spam |
| 新增 | `lf_mixed_sentiment_comment` | CoverageSynthesizer | 转折词前后正负评价并存表达真实观点→non-spam |
