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



def lf_sports_game_recap(text):
    import re
    t = text.lower()
    if re.search(r'\b\d+ points\b', t) and re.search(r'\b(victory|overtime|season opener|win|beat|defeated|scored)\b', t):
        return 1
    if re.search(r'\b(victory|overtime|season opener|touchdown|home run|3-pointer|three-pointer|free throw|game-tying)\b', t) and re.search(r'\b(team|coach|game|scored|points|league|season)\b', t):
        return 1
    if re.search(r'\bscored\b', t) and re.search(r'\bpoints\b', t):
        return 1
    if re.search(r'\b(coach|manager|quarterback|pitcher|roster|free agent|hired|signed)\b', t) and re.search(r'\b(team|coach|season|league|baseball|basketball|football|mets|yankees|sox)\b', t):
        return 1
    return -1

def lf_tech_product_internet(text):
    import re
    t = text.lower()
    tech = ['microsoft', 'linux', 'open-source', 'open source', 'web browser', 'browser', 'website', 'online', 'broadband', 'wireless', 'video game', 'handheld', 'console', 'nintendo', 'xbox', 'playstation', 'dvd', 'digital', 'chip', 'processor', 'gadget', 'download', 'application', 'server', 'dot-com', 'e-commerce', 'search engine', 'operating system', 'windows', 'mobile phone', 'cell phone', 'camera', 'robot', 'satellite', 'genome', 'vaccine', 'biotech', 'nanotech', 'spacecraft', 'astronaut']
    hits = sum(1 for w in tech if w in t)
    if hits >= 2:
        return 3
    if re.search(r'\b(microsoft|linux|nintendo|xbox|playstation|firefox|google|yahoo|broadband|wireless|operating system)\b', t):
        return 3
    if re.search(r'\b(web|technology|video|mobile|phones|users|version|space|digital)\b', t) and re.search(r'\b(new|launch|release|announce|service|product|device|network|screen|download)\b', t):
        return 3
    return -1

def lf_world_disaster_conflict(text):
    import re
    t = text.lower()
    high = ['killed', 'killing', 'explosion', 'bomb', 'bombing', 'troops', 'military', 'rebels', 'insurgents', 'militants', 'refugees', 'human rights', 'foreign minister', 'defense minister', 'government forces', 'security forces', 'flood', 'floods', 'typhoon', 'earthquake', 'landslide', 'disaster', 'evacuated', 'casualties', 'death toll', 'peace talks', 'united nations']
    if sum(1 for w in high if w in t) >= 2:
        return 0
    if re.search(r'\b(killed|killing|explosion|insurgents|militants|troops|typhoon|earthquake|landslide|refugees)\b', t) and re.search(r'\b(officials?|police|said|people|government|military|security|forces|region|northern|southern|minister)\b', t):
        return 0
    return -1

def lf_biz_retail_consumer(text):
    import re
    t = text.lower()
    retail = ['retail', 'retailer', 'retailers', 'shopping', 'shoppers', 'consumer confidence', 'consumer spending', 'holiday season', 'thanksgiving', 'chain store', 'department store', 'wal-mart', 'discount', 'merchandise', 'same-store', 'gift', 'e-commerce', 'sales rose', 'sales fell']
    hits = sum(1 for w in retail if w in t)
    if hits >= 2:
        return 2
    if re.search(r'\b(retail|shoppers?|consumer confidence|holiday shopping)\b', t) and re.search(r'\b(sales|percent|billion|million|spending|season)\b', t):
        return 2
    return -1

def lf_biz_finance_distress(text):
    import re
    t = text.lower()
    high = ['bankruptcy', 'liquidation', 'bankrupt', 'insolvency', 'investors', 'shareholders', 'stock market', 'shares rose', 'shares fell', 'shares closed', 'stock rose', 'stock fell', 'chief executive', 'public offering', 'profit warning', 'credit rating', 'debt']
    fin = ['shares', 'stocks', 'investor', 'profit', 'revenue', 'billion', 'percent', 'earnings', 'acquisition', 'merger', 'buyout', 'deal', 'chief executive', 'company']
    if any(w in t for w in high) and (re.search(r'\b\d+\s*percent\b', t) or 'billion' in t or 'million' in t or 'shares' in t):
        return 2
    if sum(1 for w in fin if w in t) >= 3:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_game_recap, lf_tech_product_internet, lf_world_disaster_conflict, lf_biz_retail_consumer, lf_biz_finance_distress]
