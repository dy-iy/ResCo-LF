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



def lf_sports_team_match(text):
    import re
    t = text.lower()
    if re.search(r'\b(video game|video games|game console|computer game|game maker)\b', t):
        return -1
    sports = re.findall(r'\b(game|games|points|team|teams|coach|victory|win|wins|scored|scoring|league|cup|football|basketball|baseball|hockey|quarterback|innings|goal|goals|player|players|match|matches|tournament)\b', t)
    strong = re.findall(r'\b(points|victory|coach|scored|league|cup|football|basketball|baseball|hockey|quarterback|innings|goals?|tournament)\b', t)
    if len(sports) >= 2 and len(strong) >= 1:
        return 1
    if len(sports) >= 3:
        return 1
    return -1

def lf_tech_digital_device(text):
    import re
    t = text.lower()
    tech = re.findall(r'\b(mobile|phones?|handheld|devices?|wireless|broadband|online|web|website|websites|email|browser|download\w*|digital|gadget\w*|chips?|processors?|servers?|networks?|consoles?|cameras?|video|music|windows|linux|microsoft|hd dvd|blu-ray|high-definition)\b', t)
    ctx = re.findall(r'\b(technology|tech|users?|service|services|product|products|launch\w*|version|standard|system|systems|feature|features|device|devices|platform|online)\b', t)
    if len(tech) >= 2:
        return 3
    if len(tech) >= 1 and len(ctx) >= 1:
        return 3
    return -1

def lf_biz_retail_consumer(text):
    import re
    t = text.lower()
    retail = re.findall(r'\b(retail|retailer|retailers|shopping|consumer|consumers|merchandise|store|stores|department store|holiday season|commerce|shopper|shoppers)\b', t)
    money = re.findall(r'\b(sales|revenue|profit|profits|prices?|billion|million|percent|market|spending|earnings?|costs?)\b', t)
    if len(retail) >= 2:
        return 2
    if len(retail) >= 1 and len(money) >= 1:
        return 2
    return -1

def lf_biz_deal_scale(text):
    import re
    t = text.lower()
    deal = re.search(r'\b(acquir\w*|acquisition|acquisitions|merger|mergers|buyout|bid|bids|deal|deals|sell|sells|sold|sale|purchase|purchas\w*)\b', t)
    scale = re.search(r'\b(billion|million|shares?|stock|equity|valuation|valued|worth|cash|percent|market value)\b', t)
    company = re.search(r'\b(company|companies|corp|corporation|inc|ltd|group|firm|business|bank|investors?|chief executive)\b', t)
    if deal and scale and company:
        return 2
    return -1

def lf_biz_labor_macro(text):
    import re
    t = text.lower()
    macro = re.findall(r'\b(unemployment|layoffs?|payrolls|wages|inflation|economic growth|gdp|manufacturing|factory|factories|trade deficit|workers?|employ\w*|hiring|job cuts|job growth|jobs)\b', t)
    ctx = re.findall(r'\b(economy|economic|economist|percent|market|company|companies|industry|report|bank|prices|costs|government|data)\b', t)
    if len(macro) >= 2:
        return 2
    if len(macro) >= 1 and len(ctx) >= 1:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_team_match, lf_tech_digital_device, lf_biz_retail_consumer, lf_biz_deal_scale, lf_biz_labor_macro]
