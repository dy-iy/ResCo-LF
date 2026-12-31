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
    core = re.findall(r'\b(?:acquisition|merger|buyout|takeover|dividend|ipo|quarterly)\b', t)
    stake = re.findall(r'(?<!at )\bstake\b', t)
    exch = re.findall(r'\b(?:nasdaq|nyse)\b', t)
    weak = re.findall(r'\b(?:shares|profit|revenue|earnings|sales|analyst|chief executive|board of directors)\b', t)
    if len(set(core)) >= 1:
        return 2
    if stake and (exch or weak or re.search(r'\b(?:acquir\w*|bought|purchas\w*|controlling|majority|minority)\b', t)):
        return 2
    if exch and weak:
        return 2
    if len(set(weak)) >= 3:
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



def lf_tech_digital_media_science(text):
    import re
    t = text.lower()
    strong = ['video game', 'video games', 'game console', 'playstation', 'xbox', 'nintendo', 'ringtone', 'download', 'downloads', 'broadband', 'wireless', 'web', 'website', 'browser', 'spam', 'virus', 'malware', 'researchers', 'scientists', 'satellite', 'telescope', 'gadget', 'gadgets', 'version', 'upgrade', 'telco', 'telcos']
    medium = ['music', 'song', 'album', 'cellphone', 'mobile phone', 'handset', 'space', 'security', 'technology', 'tech', 'digital', 'electronic', 'device', 'devices', 'chip', 'chips', 'server', 'servers', 'pc', 'study', 'research']
    sh = 0
    for w in strong:
        if w in t:
            sh += 1
    mh = 0
    for w in medium:
        if w in t:
            mh += 1
    if sh >= 2:
        return 3
    if sh >= 1 and mh >= 1:
        return 3
    if ('&lt;strong&gt;' in t or '<strong>' in t) and (sh + mh >= 1):
        return 3
    return -1

def lf_biz_corporate_leadership_regulatory(text):
    import re
    t = text.lower()
    role = re.search(r'\b(?:chief executive|chief financial|ceo|cfo|chairman|president and chief|board of directors|shareholders?|executive)\b', t)
    action = re.search(r'\b(?:resigned|resign|step down|stepped down|appointed|named|hired|fired|ousted|sued|lawsuit|settlement|antitrust|regulators?|securities and exchange|fda|approval|approved|recall|bankruptcy|chapter 11)\b', t)
    company = re.search(r'\b(?:inc|corp|corporation|co\.|ltd|company|firm|group|maker|manufacturer)\b', t)
    biz_context = re.search(r'\b(?:drug|drugs|medicine|pharmaceutical|merger|acquisition|deal|buy|purchase|invest|investment|product|products|brand|shares|stock|profit|revenue|sales)\b', t)
    if role and action:
        return 2
    if action and company and biz_context:
        return 2
    if re.search(r'\b(?:fda|antitrust|regulators?|securities and exchange)\b', t) and company and re.search(r'\b(?:drug|approval|approved|merger|acquisition|lawsuit|settlement|shares|stock|profit|revenue|sales)\b', t):
        return 2
    return -1

def lf_world_iraq_attack_casualty(text):
    import re
    t = text.lower()
    loc = re.search(r'\b(?:iraq|iraqi|baghdad|fallujah|mosul|tikrit|baiji|ramadi|najaf|karbala)\b', t)
    violence = re.search(r'\b(?:killed|killing|dead|died|bomb|bombing|explosion|attack|attacks|ambush|shooting|gunmen|militants|marines|soldier|soldiers|forces|casualties|wounded)\b', t)
    official = re.search(r'\b(?:official|officials|police|military|said|reuters|afp|ap)\b', t)
    if loc and violence and official:
        return 0
    if violence and official and re.search(r'\b(?:baghdad|fallujah|mosul|tikrit|baiji|ramadi|najaf|karbala)\b', t):
        return 0
    return -1

def lf_biz_market_metrics(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:percent|per cent|billion|million|dollars|cents)\b', t):
        return -1
    terms = 0
    for w in ['shares', 'stock', 'stocks', 'investor', 'investors', 'profit', 'profits', 'revenue', 'revenues', 'sales', 'earnings', 'bankruptcy', 'debt', 'dividend', 'merger', 'acquisition', 'buyout', 'ipo', 'nasdaq', 'dow', 'index', 'market', 'markets']:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            terms += 1
    if terms >= 2:
        return 2
    if terms >= 1 and re.search(r'\b(?:rose|fell|gained|dropped|climbed|slumped|surged|declined|increased|decreased)\b', t):
        return 2
    return -1

def lf_biz_trade_macro_indicators(text):
    import re
    t = text.lower()
    indicators = ['trade deficit', 'trade surplus', 'current account', 'gross domestic', 'gdp', 'inflation', 'consumer prices', 'producer prices', 'unemployment', 'jobless', 'payrolls', 'retail sales', 'industrial output', 'factory orders', 'housing starts', 'consumer confidence', 'interest rates', 'central bank', 'budget deficit', 'exports', 'imports', 'tariff', 'tariffs', 'manufacturing']
    hits = 0
    for w in indicators:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    if hits >= 1 and re.search(r'\b(?:percent|billion|million|rose|fell|grew|declined|increased|decreased|expanded|slowed)\b', t):
        return 2
    return -1



def lf_world_disaster_casualties(text):
    import re
    t = text.lower()
    casualty = re.search(r'\b(killed|killings|dead|deaths|died|injured|wounded|missing|casualties)\b', t)
    disaster = re.search(r'\b(flood|floods|flooding|typhoon|storm|hurricane|earthquake|quake|landslide|mudslide|explosion|blast|fire|crash|collapsed|derail|mine|miners|rescuers|rescue|evacuated|displaced|famine|drought)\b', t)
    official = re.search(r'\b(officials?|police|authorities|rescuers?|agency|minister|government|report(?:ed)?|said)\b', t)
    if casualty and disaster:
        return 0
    if casualty and official and re.search(r'\b(at least|killed|died|dead)\b', t) and re.search(r'\b(people|civilians|soldiers|miners|residents|passengers)\b', t):
        return 0
    return -1

def lf_biz_energy_oil_companies(text):
    import re
    t = text.lower()
    strong = re.search(r'\b(oil prices|crude oil|natural gas|oil company|energy company|opec|refinery|petroleum|gasoline|oil production|oil exports)\b', t)
    energy = len(re.findall(r'\b(oil|crude|gas|opec|barrel|barrels|refin|petroleum|gasoline|energy|fuel|pipeline|yukos|gazprom|exxon|chevron|shell|bp)\b', t))
    biz = len(re.findall(r'\b(company|companies|corp|shares|stock|stocks|market|markets|prices|price|billion|million|profit|revenue|investors|production|exports|bid|deal|sale|trading|analysts|executive)\b', t))
    if strong and energy >= 1:
        return 2
    if energy >= 2 and biz >= 2:
        return 2
    return -1

def lf_world_diplomacy_state(text):
    import re
    t = text.lower()
    strong = re.search(r'\b(foreign minister|secretary of state|prime minister|president|international conference|human rights|security council|united nations|peace talks|peace deal|diplomatic|envoy|summit|sanctions|treaty|foreign ministry)\b', t)
    state = re.search(r'\b(government|officials?|country|countries|nation|nations|international|border|region|leader|leaders|minister|court|ruling|law|policy)\b', t)
    if re.search(r'\b(international conference|human rights|security council|united nations|foreign minister|foreign ministry|peace talks|peace deal|diplomatic relations|sanctions)\b', t):
        return 0
    if strong and state:
        return 0
    return -1

def lf_biz_fda_drug_safety(text):
    import re
    t = text.lower()
    if re.search(r'\b(food and drug administration|fda|drug safety|drug approval|prescription drug|prescription drugs|pharmaceutical|pharmaceuticals|clinical trial|clinical trials)\b', t):
        return 2
    drug = len(re.findall(r'\b(drug|drugs|medicine|medicines|medication|pill|pills|vaccine|vaccines|therapy|therapies|patient|patients|safety|agency|regulator|regulators)\b', t))
    if drug >= 4 and re.search(r'\b(drug|drugs|medicine|medication|vaccine|therapy)\b', t) and re.search(r'\b(fda|agency|regulator|safety|approval|warning|ban|withdraw|recall)\b', t):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_team_match, lf_tech_digital_device, lf_biz_retail_consumer, lf_biz_deal_scale, lf_biz_labor_macro, lf_tech_digital_media_science, lf_biz_corporate_leadership_regulatory, lf_world_iraq_attack_casualty, lf_biz_market_metrics, lf_biz_trade_macro_indicators, lf_world_disaster_casualties, lf_biz_energy_oil_companies, lf_world_diplomacy_state, lf_biz_fda_drug_safety]
