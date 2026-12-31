"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    text = text.lower()
    if not re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:budget|tax(?:es)?|trade agreement|free trade|deficit|welfare|shares?|stocks?|earnings|revenue|profits?|company|corp|inc\.|ceo|chief executive|contract|acquir(?:ed|es|ing|sition)|merger|investors?|coach|basketball|baseball|football)\b', text):
        if not re.search(r'\b(?:election|diplomat|united nations|war|conflict|military|sanctions|treaty|summit)\b', text):
            return ABSTAIN
    return 0


def lf_world_conflict(text):
    import re
    text = text.lower()
    if re.search('\\b(?:troops|insurgents|ceasefire|peace talks|suicide bomb|militants|hostages)\\b', text):
        return 0
    return ABSTAIN


def lf_sports_competition(text):
    import re
    text = text.lower()
    if re.search('\\b(?:olympic|olympics|grand slam|world cup|championship|tournament|playoffs)\\b', text):
        return 1
    return ABSTAIN


def lf_sports_results(text):
    import re
    text = text.lower()
    if re.search('\\b(?:soccer|baseball|basketball|tennis|touchdown|quarterback|striker|home run)\\b', text):
        return 1
    return ABSTAIN


def lf_business_earnings(text):
    import re
    text = text.lower()
    if re.search('\\b(?:quarterly (?:profit|earnings|revenue)|net (?:profit|income)|stock market|share price|wall street)\\b', text):
        return 2
    return ABSTAIN


def lf_business_economy(text):
    import re
    text = text.lower()
    if re.search('\\b(?:interest rates?|federal reserve|inflation|trade deficit|crude oil|unemployment|merger|acquisition)\\b', text):
        return 2
    return ABSTAIN


def lf_technology_computing(text):
    import re
    text = text.lower()
    if re.search('\\b(?:software|computer|computers|internet|cybersecurity|operating system|search engine|microchip|semiconductor)\\b', text):
        return 3
    return ABSTAIN


def lf_technology_science(text):
    import re
    text = text.lower()
    if re.search('\\b(?:nasa|spacecraft|satellite|astronomers|scientists|genome|mars rover|stem cells)\\b', text):
        return 3
    return ABSTAIN




def lf_business_fx_commodities(text):
    t = text.lower()
    strong = ['dollar', 'euro', 'yen', 'oil prices', 'crude oil', 'crude', 'stocks', 'bonds', 'currency', 'exchange rate', 'treasury']
    weak = ['percent', 'rose', 'fell', 'gain', 'loss', 'market', 'trading', 'investor']
    s = 0
    for w in strong:
        if w in t:
            s += 1
    wc = 0
    for w in weak:
        if w in t:
            wc += 1
    if s >= 2 or (s >= 1 and wc >= 2):
        return 2
    return -1

def lf_world_mideast_nuclear(text):
    t = text.lower()
    mideast = ['iran', 'tehran', 'iaea', 'uranium', 'enrichment', 'palestinian', 'arafat', 'yasser', 'israel', 'gaza', 'west bank', 'hamas', 'hezbollah', 'lebanon']
    nuclear = ['nuclear', 'atomic', 'warhead', 'reactor', 'weapon']
    m = 0
    n = 0
    for w in mideast:
        if w in t:
            m += 1
    for w in nuclear:
        if w in t:
            n += 1
    if m >= 2 or (m >= 1 and n >= 1):
        return 0
    return -1

def lf_sports_cricket_terms(text):
    t = text.lower()
    import re
    if 'cricket' in t:
        if re.search(r'\b(innings|wicket|batsman|bowler|spinner|test|series|one-day|odi|south africa|india|australia|england|pakistan|sri lanka|west indies|new zealand)\b', t):
            return 1
    if re.search(r'\b(test match|test series|first test|second test|third test)\b', t) and re.search(r'\b(india|south africa|australia|england|pakistan|sri lanka|west indies|new zealand)\b', t):
        return 1
    return -1

def lf_business_corporate_action(text):
    t = text.lower()
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'acquisition', 'merger', 'buyout', 'stake', 'quarterly', 'dividend', 'analyst', 'nasdaq', 'nyse', 'ipo', 'chief executive', 'board of directors', 'takeover']
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'stake', 'dividend', 'nasdaq', 'nyse', 'ipo', 'quarterly']
    n = 0
    s = 0
    for w in terms:
        if w in t:
            n += 1
    for w in strong:
        if w in t:
            s += 1
    if s >= 1 or n >= 3:
        return 2
    return -1



def lf_sports_team_result(text):
    import re
    low = text.lower()
    sports_terms = ["scored", "points", "victory", "defeated", "overtime", "league", "coach", "team", "football", "basketball", "baseball", "hockey", "tennis", "golf", "match", "tournament", "playoff", "inning", "touchdown", "goal", "rebound", "assist", "halftime", "roster", "drafted", "injured", "pitcher", "quarterback", "foul", "penalty", "cup", "win", "won", "beat"]
    neg_terms = ["video game", "software", "computer", "internet", "online", "company", "shares", "percent", "market", "prices", "oil", "technology"]
    hits = 0
    for t in sports_terms:
        if re.search(r"\b" + re.escape(t) + r"\b", low):
            hits += 1
    neg_hits = 0
    for t in neg_terms:
        if t in low:
            neg_hits += 1
    if hits >= 2 and hits - neg_hits >= 2:
        return 1
    return -1

def lf_tech_consumer_electronics(text):
    low = text.lower()
    tech_terms = ["mobile phone", "cell phone", "handset", "device", "gadget", "chip", "processor", "browser", "website", "online", "download", "digital", "camera", "music player", "dvd", "hd dvd", "video game", "console", "wireless", "broadband", "operating system", "linux", "server", "application", "platform", "pixel", "screen", "hard drive", "memory", "router"]
    strong_terms = ["mobile phone", "cell phone", "handset", "gadget", "chip", "processor", "browser", "hd dvd", "video game", "operating system", "linux", "wireless", "broadband", "router"]
    hits = 0
    for t in tech_terms:
        if t in low:
            hits += 1
    if hits >= 2:
        return 3
    for t in strong_terms:
        if t in low:
            return 3
    return -1

def lf_biz_retail_shopping(text):
    low = text.lower()
    retail_terms = ["retail", "shopper", "shoppers", "shopping season", "holiday shopping", "department store", "supermarket", "merchandise", "consumer confidence", "consumer spending", "same-store", "black friday", "thanksgiving weekend", "discounter", "apparel"]
    metric_terms = ["sales", "percent", "billion", "million", "profit", "revenue", "shares", "market", "consumer", "company"]
    retail_hits = 0
    for t in retail_terms:
        if t in low:
            retail_hits += 1
    metric_hits = 0
    for t in metric_terms:
        if t in low:
            metric_hits += 1
    if retail_hits >= 1 and metric_hits >= 1:
        return 2
    return -1

def lf_sports_score_pattern(text):
    import re
    low = text.lower()
    patterns = [
        r"\b\d+\s+points\b[^.]{0,80}\b(victory|win|winning|lead|led|over|beat|defeat|defeated)\b",
        r"\b(victory|win|beat|defeated|routed|edged|downed)\b[^.]{0,80}\b\d+\s+points\b",
        r"\b\d+\s*-\s*\d+\b[^.]{0,40}\b(victory|win|loss|overtime|final)\b",
        r"\bscored\s+\d+\s+points\b",
        r"\b(game-tying|go-ahead)\b[^.]{0,40}\b(points|goal|basket|field goal|touchdown)\b"
    ]
    for p in patterns:
        if re.search(p, low):
            return 1
    return -1

def lf_biz_bankruptcy_distress(text):
    low = text.lower()
    distress = ["bankruptcy", "chapter 11", "liquidation", "creditors", "insolvent", "insolvency", "default", "restructuring", "writedown", "impairment", "job cuts", "lay off", "layoffs", "debt"]
    context = ["company", "corp", "firm", "group", "business", "shares", "investor", "chief executive", "oil giant", "debt"]
    d_hit = 0
    for t in distress:
        if t in low:
            d_hit += 1
    if d_hit >= 1:
        for t in context:
            if t in low:
                return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_team_result, lf_tech_consumer_electronics, lf_biz_retail_shopping, lf_sports_score_pattern, lf_biz_bankruptcy_distress]
