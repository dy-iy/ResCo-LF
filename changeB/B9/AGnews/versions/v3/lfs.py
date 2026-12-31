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

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_business_reuters_ticker, lf_sports_scoreline_hint, lf_scitech_gadget_hardware, lf_biz_market_metrics, lf_biz_trade_merger_lex, lf_biz_deal_announcement]
