# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 本轮补足ham中的音乐评价、记忆共鸣与短评残差，并用模糊域名和价目表覆盖spam。；PrecisionSurgeon: 补强怀旧基线LF的自promo守卫,拦截引流式'check my...'错例

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_domain_cta_visit_spam` | CoverageSynthesizer | 行动号召与普通或空格混淆域名共现，覆盖spam引流簇。 |
| 新增 | `lf_song_opinion_context_ham` | CoverageSynthesizer | 音乐/歌曲词与评价词共现且无推广线索，覆盖ham歌曲评价簇。 |
| 新增 | `lf_music_memory_attachment_ham` | CoverageSynthesizer | 音乐词结合回忆/情感和第一人称，覆盖ham怀旧共鸣长评。 |
