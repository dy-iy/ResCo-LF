# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: non-spam闲聊笑声/价格吐槽/对话提问残差与spam混淆域名、搜索引流残差，3+2互补；PrecisionSurgeon: 收紧频道推广至明确请求，评价LF加引流守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_obfuscated_domain_spam` | CoverageSynthesizer | spam：括号dot混淆、可疑短域名与共享URL结构引流 |
| 新增 | `lf_casual_laughter_chat` | CoverageSynthesizer | non-spam：笑声表情与玩笑标记，排除推广词后判定0 |
| 新增 | `lf_search_bait_spam` | CoverageSynthesizer | spam：引导去搜索+听闻/怀疑语气+获利或赠品诱饵 |
| 新增 | `lf_conversational_question_reply` | CoverageSynthesizer | non-spam：短评论以问句回应作者/他人，非推广问询 |
| 新增 | `lf_price_value_quip` | CoverageSynthesizer | non-spam：含金额数字+性价比评价，无推广与赚钱话术 |
