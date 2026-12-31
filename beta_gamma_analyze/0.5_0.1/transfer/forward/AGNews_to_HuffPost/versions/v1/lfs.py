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
    import re
    t = text.lower()
    terms = r'\b(?:shares|profit|revenue|earnings|sales|acquisition|merger|buyout|stake|quarterly|dividend|analyst|nasdaq|nyse|ipo|chief executive|board of directors|takeover)\b'
    strong = r'\b(?:acquisition|merger|buyout|takeover|stake|dividend|nasdaq|nyse|ipo|quarterly)\b'
    n = len(set(re.findall(terms, t)))
    s = len(set(re.findall(strong, t)))
    if s >= 1 or n >= 3:
        return 2
    return ABSTAIN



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
    import re
    low = text.lower()
    entity = re.search(r'\b(?:company|companies|corp|corporation|inc|ltd|firm|group|plc|shares|shareholders|investors|chief executive|ceo|employees|workers|airline|bank)\b', low)
    severe = re.search(r'\b(?:bankruptcy|chapter 11|liquidation|insolven(?:t|cy)|restructuring|writedown|write-down|impairment|layoffs?|job cuts|laid off)\b', low)
    if severe and entity:
        return 2
    distress = re.search(r'\b(?:creditors?|default(?:ed|s)?|debts?|bondholders|lenders)\b', low)
    sovereign = re.search(r'\b(?:paris club|sovereign|creditor nations|nations|countries|finance ministry|president|prime minister|minister|government|treaty)\b', low)
    if distress and entity:
        if sovereign and not re.search(r'\b(?:bankruptcy|chapter 11|liquidation)\b', low):
            return ABSTAIN
        return 2
    return ABSTAIN



def lf_biz_company_deal_lexicon(text):
    import re
    t = text.lower()
    biz_terms = ["company", "companies", "corp", "inc", "ltd", "firm", "group", "business", "executive", "chief executive", "investor", "shareholder", "shares", "profit", "revenue", "sales", "prices", "cost", "costs", "savings", "deal", "agreement", "acquisition", "acquire", "acquired", "merger", "joint venture", "partnership", "subsidiary", "division", "factory", "plant", "workers", "employees", "oil", "crude", "barrel", "opec", "refinery", "energy", "gas", "pipeline", "production", "output", "retail", "consumer", "contract", "supplier", "customer"]
    comp_terms = ["game", "coach", "team", "season", "player", "league", "cup", "football", "basketball", "baseball", "killed", "police", "militant", "militants", "troops", "bomb", "explosion", "web", "online", "users", "spam", "email", "microsoft", "yahoo", "windows", "browser"]
    b = 0
    for w in biz_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            b += 1
    c = 0
    for w in comp_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            c += 1
    if b >= 3 and b - c >= 2:
        return 2
    return -1

def lf_tech_web_services(text):
    import re
    t = text.lower()
    strong = ["spam", "browser", "search engine", "website", "web site", "web-based", "homepage", "msn", "yahoo", "microsoft", "windows", "users", "subscriber", "subscribers", "broadband", "wireless", "wi-fi", "bluetooth", "email", "e-mail", "spyware", "vulnerability", "beta", "domain", "server", "download", "upload", "streaming", "blog", "podcast", "instant message", "handset", "cell phone", "mobile phone", "telecom", "telecommunications", "online service", "web service", "dot-com", "dotcom"]
    moderate = ["web", "online", "service", "version", "technology", "digital", "video", "music", "network", "device", "gadget", "chip", "platform", "application", "interface", "site", "page", "update", "messaging", "chat", "file sharing", "peer-to-peer", "p2p", "virus"]
    biz = ["shares", "stocks", "investor", "investors", "profit", "revenue", "earnings", "sales", "prices", "oil", "crude", "company", "chief executive", "acquisition", "merger", "percent", "billion", "million", "retail", "consumer"]
    other = ["game", "coach", "team", "season", "player", "league", "cup", "killed", "killing", "died", "police", "militant", "militants", "troops", "bomb", "explosion"]
    strong_hits = 0
    tc = 0
    for w in strong:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            strong_hits += 1
            tc += 2
    for w in moderate:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            tc += 1
    b = 0
    for w in biz:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            b += 1
    o = 0
    for w in other:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            o += 1
    if strong_hits == 0 or tc < 3:
        return -1
    if b >= 2 and b >= tc:
        return -1
    if o >= 2:
        return -1
    return 3

def lf_world_casualty_official(text):
    import re
    t = text.lower()
    inc_pat = r'\b(killed|killing|died|dead|death toll|wounded|injured|explosion|blast|bomb|bombing|attack|shooting|clashes|violence|massacre|crash|flood|earthquake|rescue|rescued|rescuers|militants?|insurgents?|troops?|soldiers?|military)\b'
    if not re.search(inc_pat, t):
        return -1
    if re.search(r'\b(game|coach|team|season|player|league|cup|shares|stocks|investors?|profit|revenue|chief executive|acquisition|merger|web|online|users|spam|email|microsoft|yahoo|windows|browser)\b', t):
        return -1
    inc_hits = len(re.findall(inc_pat, t))
    strong_source = re.search(r'\b(official|officials|government|police|ministry|security|spokesman|spokeswoman|agency|reuters|afp|associated press)\b', t)
    attribution = re.search(r'\b(said|reported|according to)\b', t)
    if inc_hits >= 2 and strong_source:
        return 0
    if inc_hits >= 1 and re.search(r'\b(killed|killing|died|death toll|wounded|injured|explosion|blast|bomb|bombing|attack|shooting|clashes|massacre|militants?|insurgents?|troops?|soldiers?|rescued|rescuers)\b', t) and strong_source and attribution:
        return 0
    return -1



def lf_biz_corporate_finance_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:nba|nfl|mlb|nhl|touchdown|innings|quarterback|world series|super bowl|coach|playoffs?)\b', t):
        return -1
    strong_pat = re.compile(r'\b(?:profit|profits|revenue|revenues|sales|earnings|shareholder|shareholders|investor|investors|stock|stocks|shares|bank|banks|banking|lender|lenders|merger|mergers|acquisition|acquisitions|dividend|dividends|debt|mortgage|pension fund|mutual fund|hedge fund|retailer|retailers|manufacturer|manufacturers|supplier|suppliers|ceo|chief executive|board of directors)\b')
    firm_pat = re.compile(r'\b(?:company|companies|corp|corporation|inc|ltd|firm|firms|business|businesses|enterprise|enterprises|group|groups|executive|executives|industry|consumer|consumers|contract|contracts|deal|deals|factory|factories|plant|plants)\b')
    s = len(set(strong_pat.findall(t)))
    f = len(set(firm_pat.findall(t)))
    if s >= 2 or (s >= 1 and f >= 2):
        return 2
    return -1

def lf_world_international_politics_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:nba|nfl|mlb|nhl|touchdown|innings|quarterback|world series|super bowl|coach|playoffs?)\b', t):
        return -1
    high_pat = re.compile(r'\b(?:foreign minister|defence minister|defense minister|interior minister|prime minister|foreign ministry|diplomat|diplomats|diplomatic|envoy|ambassador|embassy|peace talks|peace treaty|sanctions|ceasefire|truce|coalition forces|peacekeeping|humanitarian|refugees|parliament|opposition leader|ruling party|sovereignty|occupation|separatist|separatists|insurgent|insurgents|militant|militants|militia|militias|guerrilla|guerrillas|troops|military offensive|taliban|al-qaeda|detained|detention|house arrest|democracy leader|party officials)\b')
    conflict_pat = re.compile(r'\b(?:attack|attacks|killed|killing|injured|wounded|bomb|bombing|blast|explosion|shooting|gunmen|ambush|violence|clashes|fighting|raid|offensive)\b')
    inst_pat = re.compile(r'\b(?:government|officials?|president|leader|party|court|trial|sentenced|arrested|opposition|parliament|verdict)\b')
    mil_pat = re.compile(r'\b(?:military|troops|convoy|soldiers?|army|navy|air strike)\b')
    h = len(set(high_pat.findall(t)))
    c = len(set(conflict_pat.findall(t)))
    ins = len(set(inst_pat.findall(t)))
    m = len(set(mil_pat.findall(t)))
    if h >= 2 or (h >= 1 and c >= 1) or (h >= 1 and ins >= 2) or (c >= 2 and ins >= 1) or (c >= 1 and m >= 1):
        return 0
    return -1

def lf_tech_space_research_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:nba|nfl|mlb|nhl|touchdown|innings|quarterback|world series|super bowl|coach|playoffs?)\b', t):
        return -1
    space_pat = re.compile(r'\b(?:space|spacecraft|satellite|satellites|orbit|orbiting|mars|planet|planets|telescope|galaxy|galaxies|asteroid|asteroids|lunar|moon|astronaut|astronauts|shuttle|rover|probe|observatory|universe|solar|comet|comets|hubble|jupiter|saturn|neptune|mercury|venus|space station)\b')
    science_pat = re.compile(r'\b(?:researchers?|study|studies|experiments?|discovery|discovered|genes?|dna|cells|species|fossils?|evolution|viruses?|vaccines?|climate|earthquake|volcano|ocean|biologists|physicists|astronomers)\b')
    fin_pat = re.compile(r'\b(?:sales|revenue|profit|stock|stocks|shares|market|bank|economy|percent|billion|dollar|prices)\b')
    s = len(set(space_pat.findall(t)))
    sc = len(set(science_pat.findall(t)))
    if s >= 2:
        return 3
    if s >= 1 and sc >= 2:
        return 3
    if s >= 1 and sc >= 1 and not fin_pat.search(t):
        return 3
    if sc >= 2 and not fin_pat.search(t):
        return 3
    return -1

def lf_biz_financial_metric_pattern(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:nba|nfl|mlb|nhl|touchdown|innings|quarterback|world series|super bowl|coach|playoffs?)\b', t):
        return -1
    fin_pat = re.compile(r'\b(?:sales|revenue|profit|earnings|income|cost|costs|price|prices|stock|stocks|shares|market|economy|economic|oil|crude|dollar|euro|trade|deficit|growth|output|production|spending|budget|investment|fund|index|contract|unemployment|inflation|jobs?)\b')
    if not fin_pat.search(t):
        return -1
    pct = re.search(r'\b\d+(?:\.\d+)?\s*(?:percent|per cent|pct)\b', t)
    money = re.search(r'(?:\$|us\$|u\.s\.\$|usd\s?)\s?\d[\d,.]*\s*(?:billion|million|trillion|bn|mln)?|\b\d[\d,.]*\s*(?:billion|million|trillion)\s*(?:dollars|usd)\b', t)
    if pct and money:
        return 2
    if pct and re.search(r'\b(?:rose|rise|risen|fell|fall|drop|grew|growth|declined|increased|decreased|up|down|higher|lower|gain|sales|revenue|profit|economy|prices)\b', t):
        return 2
    if money and re.search(r'\b(?:sales|revenue|profit|deal|contract|acquisition|merger|fund|investment|shares|price|cost|budget)\b', t):
        return 2
    return -1

def lf_biz_macro_fiscal_lexicon(text):
    import re
    t = text.lower()
    if re.search(r'\b(?:nba|nfl|mlb|nhl|touchdown|innings|quarterback|world series|super bowl|coach|playoffs?)\b', t):
        return -1
    core_pat = re.compile(r'\b(?:interest rates?|central bank|inflation|unemployment|jobless|payrolls?|gross domestic product|gdp|trade deficit|budget deficit|recession|economic growth|economy grew|economy expanded|retail sales|consumer confidence|manufacturing|tariffs?)\b')
    aux_pat = re.compile(r'\b(?:fiscal|monetary|exports?|imports?|tax cuts?|taxes|labor market|labour market|current account|foreign investment|budget|deficit|policy makers?|policymakers?)\b')
    c = len(set(core_pat.findall(t)))
    a = len(set(aux_pat.findall(t)))
    if c >= 2 or (c >= 1 and a >= 2):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_team_result, lf_tech_consumer_electronics, lf_biz_retail_shopping, lf_sports_score_pattern, lf_biz_bankruptcy_distress, lf_biz_company_deal_lexicon, lf_tech_web_services, lf_world_casualty_official, lf_biz_corporate_finance_lexicon, lf_world_international_politics_lexicon, lf_tech_space_research_lexicon, lf_biz_financial_metric_pattern, lf_biz_macro_fiscal_lexicon]
