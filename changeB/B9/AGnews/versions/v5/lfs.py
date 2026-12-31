"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:video game|online game|computer game|gaming)\b', t):
        if not re.search(r'\b(?:election|vote|parliament|diplomat|united nations|war|conflict|military|sanctions|treaty|summit|senate|congress)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:stock market|dow jones|nasdaq|s&p|wall street|shares? (?:rose|fell|closed)|market (?:closed|hit))\b', t):
        if not re.search(r'\b(?:war|conflict|military|sanctions|treaty|summit|diplomat|united nations)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:internet|online|web|computer|software)\b', t) and re.search(r'\b(?:fund ?raising|campaign|election)\b', t):
        if not re.search(r'\b(?:war|conflict|military|sanctions|treaty|summit|diplomat|parliament|senate|congress|white house)\b', t):
            return ABSTAIN
    if re.search(r'\b(?:budget|tax(?:es|ing)?|trade agreement|free trade|deficit|welfare|shares?|stocks?|earnings|revenue|profits?|company|corp|inc\.|ceo|chief executive|contract|acquir(?:ed|es|ing|sition)|merger|investors?|shareholders?|corporate|governance|retirement|pension|economic|commerce department|treasury|federal reserve|bank|coach|basketball|baseball|football)\b', t):
        if not re.search(r'\b(?:election|diplomat|united nations|war|conflict|military|sanctions|treaty|summit)\b', t):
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
    t = text.lower()
    if re.search(r'\b(?:nasa|spacecraft|satellites?|astronomers?|scientists|genome|mars rover|stem cells)\b', t):
        if re.search(r'\bsatellites?\b', t) and re.search(r'\b(?:shares?|stocks?|trading|analyst|company|companies|operator|telecom|radio|television|holding|stake|sold|sale|chief executive|revenue|earnings|profit|merger|acquisition)\b', t) and not re.search(r'\b(?:space|orbit|launch|nasa|spacecraft|telescope|planet|moon|mars|astronomers?|rocket)\b', t):
            return -1
        return 3
    return -1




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
    if re.search(r'\b(?:rebels?|militants?|insurgents?|troops?|ceasefire|united nations|invasion)\b', t):
        if not re.search(r'\b(?:shares?|stocks?|profits?|revenues?|earnings|dividend|merger|acquisition|buyout|ipo|nasdaq|nyse)\b', t):
            return -1
    strong = re.findall(r'\b(?:acquisition|merger|buyout|takeover|dividend|ipo|quarterly|stake)\b', t)
    terms = re.findall(r'\b(?:shares?|profits?|revenues?|earnings|sales|analyst|nasdaq|nyse|chief executive|board of directors)\b', t)
    s = len(strong)
    n = len(terms)
    if s >= 2 or (s >= 1 and n >= 2) or n >= 4:
        return 2
    return -1

def lf_business_reuters_ticker(text):
    t = text.lower()
    if ('investor.reuters.com' in t) or ('fullquote.aspx' in t) or ('quickinfo' in t):
        return 2
    if ('ticker=' in t) and (('stocks' in t) or ('shares' in t) or ('nasdaq' in t) or ('nyse' in t)):
        return 2
    return -1



def lf_sports_scoreline_hint(text):
    t = text.lower()
    tech = ["video game", "nintendo", "microsoft", "console", "handheld", "dvd", "xbox", "playstation", "pc game", "optical disc"]
    if any(g in t for g in tech):
        return -1
    strong = ["scored", "scoring", "victory over", "defeated", "beat the", "shutout", "overtime", "season opener", "playoff", "innings", "touchdown", "home run", "roster", "free agent", "coach"]
    cues = ["team", "season", "league", "cup", "game", "night", "football", "basketball", "baseball", "hockey", "soccer", "tennis", "golf", "match", "points", "win", "goals"]
    s = sum(1 for w in strong if w in t)
    c = sum(1 for w in cues if w in t)
    if s >= 1 and c >= 2:
        return 1
    return -1

def lf_scitech_gadget_hardware(text):
    t = text.lower()
    if any(g in t for g in ["scored", "touchdown", "victory over", "season opener", "coach", "pitcher"]):
        return -1
    terms = ["chip", "semiconductor", "processor", "linux", "open-source", "open source", "handheld", "console", "dvd", "optical disc", "browser", "wireless", "handset", "broadband", "gadget", "cell phone", "mobile phone", "laptop", "mp3", "digital camera", "battery", "wi-fi", "wifi", "bluetooth", "storage", "server", "download", "usb", "high-definition", "fiber optic"]
    hits = sum(1 for w in terms if w in t)
    if hits >= 2:
        return 3
    if hits == 1 and any(k in t for k in ["web", "online", "technology", "microsoft", "intel", "sony", "toshiba"]):
        return 3
    return -1

def lf_biz_market_metrics(text):
    t = text.lower()
    strong = ["percent", "per cent", "shares", "profit", "revenue", "dividend", "fiscal", "investors", "crude oil", "barrel", "quarterly", "stock", "shareholders", "earnings"]
    soft = ["billion", "million", "sales", "prices", "oil", "market", "trading", "bank", "economy", "economic", "growth", "inflation", "currency", "dollar"]
    sports = ["scored", "touchdown", "victory over", "coach", "quarterback", "pitcher", "season opener", "playoff"]
    if any(g in t for g in sports):
        return -1
    s = sum(1 for w in strong if w in t)
    f = sum(1 for w in soft if w in t)
    if s >= 2 or (s >= 1 and s + f >= 3):
        return 2
    return -1

def lf_biz_trade_merger_lex(text):
    t = text.lower()
    phrases = ["world trade organization", "trade sanctions", "trade dispute", "trade talks", "antitrust", "regulator", "regulatory approval", "acquisition of", "merger", "takeover", "buyout", "private equity", "initial public offering", "joint venture", "chief executive", "chief financial", "board of directors", "chapter 11", "bankruptcy", "hedge fund", "mutual fund"]
    ctx = ["billion", "million", "deal", "company", "corp", "inc", "shares", "market", "trade", "sale", "buy", "purchase", "investors", "profit"]
    if any(p in t for p in phrases) and sum(1 for c in ctx if c in t) >= 2:
        return 2
    return -1

def lf_biz_deal_announcement(text):
    import re
    t = text.lower()
    if not re.search(r"\b(acquir|acquisi|merger|takeover|buyout|stake|shares of|deal worth|plans? to buy|plans? to sell|up for sale|initial public offering)\w*", t):
        return -1
    if re.search(r"\b(scored|touchdown|victory over|coach|pitcher|quarterback|playoffs?)\b", t):
        return -1
    if re.search(r"[\$\u00a3\u20ac]\s?\d|\d+(\.\d+)?\s?(billion|million|bn)\b", t):
        return 2
    if re.search(r"\b(company|corp\.?|inc\.?|ltd\.?|holdings|group|bank|investors|shareholders|chief executive)\b", t):
        return 2
    return -1



def lf_scitech_web_online_game(text):
    import re
    t = text.lower()
    web_terms = re.findall(r'\b(web|website|web-based|online|users|service|services|blog|blogs|blogging|network|wireless|broadband|mobile|application|applications|platform|download|downloads|browser|server|email|e-mail|search engine|portal|social network)\b', t)
    company_terms = re.findall(r'\b(microsoft|google|yahoo|aol|amazon|ebay|apple|nokia|motorola|samsung|sony|company|corp)\b', t)
    if len(web_terms) >= 2:
        return 3
    if len(web_terms) >= 1 and len(company_terms) >= 1:
        return 3
    if re.search(r'\b(web|online)\b', t) and re.search(r'\b(service|users|blog|network|shopping|publish|track)\b', t):
        return 3
    if re.search(r'\b(video game|video games|nintendo|xbox|playstation|game console|handheld|game maker|gaming)\b', t):
        if not re.search(r'\b(team|coach|league|match|cup|tournament)\b', t):
            return 3
    return -1

def lf_world_officials_casualties(text):
    import re
    t = text.lower()
    casualty = re.search(r'\b(killed|killing|dead|deaths|died|wounded|injured|casualties|bomb|explosion|attack|troops|forces|military|militants|insurgents)\b', t)
    official = re.search(r'\b(government|official|officials|minister|ministry|police|security|foreign|diplomat|leader|president|prime minister|authorities|united nations)\b', t)
    if casualty and official:
        return 0
    if re.search(r'\b(fallujah|baghdad|afghanistan|iraq|sudan|palestinian|israeli)\b', t) and re.search(r'\b(said|killed|attack|military|forces)\b', t):
        return 0
    return -1

def lf_biz_retail_consumer_lex(text):
    t = text.lower()
    strong = ['retail', 'retailer', 'shopper', 'shoppers', 'consumer confidence', 'merchandise', 'holiday shopping', 'chain store', 'same-store', 'discount', 'stores', 'spending']
    hits = sum(1 for w in strong if w in t)
    if hits >= 2:
        return 2
    if 'consumer' in t and ('spending' in t or 'confidence' in t or 'sales' in t):
        return 2
    if 'retail' in t and ('sales' in t or 'store' in t or 'shoppers' in t or 'holiday' in t):
        return 2
    return -1

def lf_sports_incident_league(text):
    import re
    t = text.lower()
    if re.search(r'\b(war|military|troops|insurgent|bomb|attack)\b', t):
        return -1
    incident = re.search(r'\b(brawl|fight|fighting|suspended|suspension|ejected|ejection|fined|misconduct|altercation|scuffle)\b', t)
    league = re.search(r'\b(nba|nfl|nhl|mlb|league|players|fans|arena|stadium|court|pitch|game|team|coach|commissioner)\b', t)
    if incident and league:
        return 1
    if re.search(r'\b(brawl|altercation|scuffle)\b', t):
        return 1
    return -1

def lf_sports_team_coach_lex(text):
    import re
    t = text.lower()
    if 'stock' in t or 'earnings' in t or 'revenue' in t:
        return -1
    team_terms = re.findall(r'\b(coach|team|roster|quarterback|pitcher|goalkeeper|striker|midfielder|franchise|squad|lineup)\b', t)
    result_terms = re.findall(r'\b(win|won|wins|beat|beats|defeated|scored|scoring|points|victory|game|season|league|cup|tournament|match)\b', t)
    if len(team_terms) >= 1 and len(result_terms) >= 2:
        return 1
    if len(team_terms) >= 2 and len(result_terms) >= 1:
        return 1
    if 'coach' in t and any(x in t for x in ['win', 'won', 'beat', 'victory', 'season', 'game']):
        return 1
    return -1



def lf_sports_statline(text):
    import re
    t = text.lower()
    if not re.search(r"\b\d{1,3}\s+(?:points|rebounds|assists|blocks|steals|goals|hits|wickets|rbi)\b", t):
        return -1
    if re.search(r"\b(?:rebounds|assists|blocks|quarter|team|game|win|victory|coach|season|center|guard|forward|night|loss|scored)\b", t):
        return 1
    return -1

def lf_biz_corporate_context(text):
    t = text.lower()
    core = ("shareholder", "quarterly", "fiscal", "revenue", "profit", "earnings", "dividend", "nasdaq", "nyse", "wall street", "merger", "acquisition", "buyout", "valuation", "chief executive", "board of directors", "corporate", "stock price", "stock rose", "stock fell", "shares rose", "shares fell", "initial public offering", "securities", "bankruptcy", "creditor", "chapter 11")
    ctx = ("company", "firm", "corporation", "inc.", "corp.", "ltd", "billion", "million", "investors", "analyst", "market share", "ceo", "chairman")
    c = sum(1 for w in core if w in t)
    k = sum(1 for w in ctx if w in t)
    if c >= 1 and c + k >= 3:
        return 2
    return -1

def lf_scitech_research_device(text):
    import re
    t = text.lower()
    head = 1 if ("&lt;strong&gt;" in t or "<strong>" in t) else 0
    tech = ("researcher", "researchers", "study", "journal", "university", "laboratory", "experiment", "prototype", "device", "sensor", "chip", "robot", "genome", "telescope", "spacecraft", "orbit", "planet", "satellite", "wireless", "bandwidth", "encryption", "malware", "spam", "processor", "gadget", "console", "playstation", "xbox", "mp3", "digital camera", "operating system", "web site", "website", "online service", "broadband", "blog", "browser", "server", "space")
    c = sum(1 for w in tech if w in t)
    if head and c >= 1:
        return 3
    if c >= 3:
        return 3
    if c >= 2 and re.search(r"\b(?:technology|technologies|digital|electronic|technical|science)\b", t):
        return 3
    return -1

def lf_sports_league_roster(text):
    t = text.lower()
    terms = ("playoff", "playoffs", "postseason", "roster", "draft", "quarterback", "touchdown", "inning", "innings", "wicket", "goalkeeper", "striker", "midfielder", "head coach", "pitching", "batting", "penalty kick", "free kick", "rebound", "assists", "lineup", "sideline", "preseason", "regular season", "title game", "tournament", "medal", "earned run")
    strong = ("playoff", "playoffs", "postseason", "quarterback", "touchdown", "wicket", "goalkeeper", "striker", "midfielder", "head coach", "inning", "innings", "batting", "preseason", "tournament", "medal", "roster")
    c = sum(1 for w in terms if w in t)
    s = sum(1 for w in strong if w in t)
    if s >= 1 and c >= 2:
        return 1
    if c >= 3:
        return 1
    return -1

def lf_biz_deal_currency(text):
    import re
    t = text.lower()
    if not re.search(r"\$?\d[\d.,]*\s*(?:billion|million|bn|mln)", t):
        return -1
    if not re.search(r"\b(?:acquir\w*|to buy|buys|bought|purchase\w*|takeover|buyout|merger|merges|stake in|divest\w*|deal)\b", t):
        return -1
    if re.search(r"\b(?:inc|corp|ltd|group|co|company|firm|bank|fund|holdings)\b", t):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_business_reuters_ticker, lf_sports_scoreline_hint, lf_scitech_gadget_hardware, lf_biz_market_metrics, lf_biz_trade_merger_lex, lf_biz_deal_announcement, lf_scitech_web_online_game, lf_world_officials_casualties, lf_biz_retail_consumer_lex, lf_sports_incident_league, lf_sports_team_coach_lex, lf_sports_statline, lf_biz_corporate_context, lf_scitech_research_device, lf_sports_league_roster, lf_biz_deal_currency]
