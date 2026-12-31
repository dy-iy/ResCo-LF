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
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'dividend', 'ipo', 'stake', 'chief executive', 'board of directors']
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'quarterly', 'analyst', 'shareholders']
    s = sum(1 for w in strong if re.search(r'\b' + re.escape(w) + r'\b', t))
    n = sum(1 for w in terms if re.search(r'\b' + re.escape(w) + r'\b', t))
    fin = re.search(r'\b(profit|profits|revenue|revenues|earnings|quarterly|sales|dividend|shareholders|shares)\b', t)
    tech = re.search(r'\b(software|gaming|video game|game console|database|semiconductor|semiconductors)\b', t)
    if tech and not fin:
        return -1
    if s >= 1 or n >= 3:
        return 2
    return -1



def lf_sports_scoring_narrative(text):
    import re
    t = text.lower()
    strong = ['scored', 'points', 'victory', 'coach', 'overtime', 'touchdown', 'rebound', 'home run', 'homer', 'goal', 'league', 'cup', 'tournament', 'innings', 'pitcher', 'quarterback', 'basket', 'free throw']
    weak = ['game', 'night', 'season', 'team', 'playing', 'against', 'host', 'visit', 'friday', 'saturday', 'sunday', 'monday', 'thursday']
    s = sum(1 for w in strong if w in t)
    if re.search(r'\bwin(s|ning)?\b', t):
        s += 1
    if re.search(r'\bmatch\b', t):
        s += 1
    k = sum(1 for w in weak if w in t)
    if 'video game' in t and s == 0:
        return -1
    if s >= 2 or (s >= 1 and k >= 1):
        return 1
    return -1

def lf_tech_digital_hardware(text):
    import re
    t = text.lower()
    core = ['microsoft', 'linux', 'hd dvd', 'blu-ray', 'optical disc', 'video game', 'handheld', 'game console', 'browser', 'firefox', 'operating system', 'windows', 'intel', 'microprocessor', 'spacecraft', 'satellite', 'genome', 'nanotech', 'broadband', 'wireless', 'search engine', 'web site', 'online service']
    tech = ['web', 'technology', 'users', 'video', 'mobile', 'phones', 'version', 'digital', 'device', 'screen', 'chip', 'download', 'streaming', 'network', 'server', 'platform']
    finance = ['profit', 'shares', 'revenue', 'earnings', 'percent', 'billion', 'sales', 'investor', 'stock']
    c = sum(1 for w in core if w in t)
    k = sum(1 for w in tech if w in t)
    f = sum(1 for w in finance if w in t)
    if f >= 2 and c == 0:
        return -1
    if c >= 1 and k >= 1:
        return 3
    if c >= 2:
        return 3
    if k >= 3 and ('new' in t or 'launch' in t or 'said' in t):
        return 3
    return -1

def lf_business_retail_consumer(text):
    import re
    t = text.lower()
    retail = ['holiday shopping', 'shopping season', 'retail', 'retailer', 'consumer confidence', 'consumer spending', 'same-store', 'merchants', 'wal-mart', 'target corp', 'home depot', 'sales']
    fin = ['prices', 'oil prices', 'shares', 'stocks', 'percent', 'billion', 'profit', 'revenue', 'investor', 'bankruptcy', 'chief executive', 'wall street', 'economy', 'inflation', 'interest rates']
    r = sum(1 for w in retail if w in t)
    f = sum(1 for w in fin if w in t)
    if ('game' in t or 'scored' in t or 'coach' in t) and not ('shares' in t or 'percent' in t or 'company' in t):
        return -1
    if r >= 1 and f >= 1:
        return 2
    if f >= 2 and ('company' in t or 'reuters' in t or 'corp' in t):
        return 2
    return -1

def lf_world_disaster_casualty(text):
    import re
    t = ' ' + text.lower() + ' '
    disaster = ['flood', 'landslide', 'typhoon', 'hurricane', 'earthquake', 'heavy rain', 'storm', 'mudslide', 'drought', 'famine', 'epidemic', 'explosion', 'bomb', 'crash', 'wildfire', 'violence', 'clashes', 'fighting']
    casualty = ['killed', 'dead', 'deaths', 'death toll', 'wounded', 'injured', 'casualties', 'missing']
    official = ['officials said', 'police said', 'authorities', 'reuters', 'afp', 'government', 'minister', 'military', 'rebels', 'united nations', 'aid', 'refugees']
    d = sum(1 for w in disaster if w in t)
    c = sum(1 for w in casualty if w in t)
    o = sum(1 for w in official if w in t)
    if d >= 1 and c >= 1:
        return 0
    if c >= 1 and o >= 1 and (d >= 1 or 'attack' in t or 'war' in t or 'troops' in t):
        return 0
    if d >= 1 and o >= 1 and ('people' in t or 'region' in t or 'country' in t):
        return 0
    return -1

def lf_business_market_debt(text):
    import re
    t = text.lower()
    distress = ['bankruptcy', 'liquidation', 'creditor', 'creditors', 'insolvent', 'default', 'debt', 'bondholder', 'restructuring', 'forced sale', 'up for sale', 'sell its', 'sell the', 'divest']
    market = ['shares', 'stocks', 'stock', 'investor', 'investors', 'wall street', 'nyse', 'nasdaq']
    finance = ['percent', 'billion', 'million', 'profit', 'revenue', 'sales', 'loss', 'prices']
    if any(w in t for w in distress):
        if ('company' in t or 'corp' in t or 'group' in t or 'shares' in t or 'reuters' in t or 'said' in t):
            return 2
    if any(w in t for w in market) and any(w in t for w in finance):
        if re.search(r'\b(rose|fell|gained|lost|closed|higher|lower|up|down|slipped|surged|dropped)\b', t):
            return 2
    if re.search(r'\b(shares?|stock)\b.{0,40}\b(percent|%)\b', t):
        return 2
    return -1



def lf_tech_online_services(text):
    import re
    t = text.lower()
    hi = set(re.findall(r"\b(?:spam|mp3|ipod\w*|browser\w*|search engine\w*|semiconductor\w*|microchip\w*|broadband|wireless|telco\w*|telecom\w*|wi-?fi|bluetooth|podcast\w*|blog\w*|domain name\w*|streaming|gadget\w*|pda|handset\w*|router\w*|encryption|virus|hacker\w*|open source|linux|xbox|playstation|game console\w*)\b", t))
    mid = set(re.findall(r"\b(?:online|web|website\w*|users?|mobile|cell ?phone\w*|video|music|download\w*|technology|digital|devices?|platform\w*|network\w*|e-?mail|high-speed|chip\w*|applications?)\b", t))
    fin = set(re.findall(r"\b(?:shares|stock|stocks|earnings|profit\w*|revenue\w*|merger|acquisition|investor\w*|sales|economy|mortgage)\b", t))
    if len(hi) >= 2:
        return 3
    if len(hi) >= 1 and len(fin) == 0 and len(mid) >= 1:
        return 3
    if len(mid) >= 2 and len(fin) == 0:
        return 3
    return -1

def lf_sports_team_coach(text):
    import re
    t = text.lower()
    strong = set(re.findall(r"\b(?:head coach|coach|coaches|quarterback\w*|touchdown\w*|running back|wide receiver|pitcher|outfielder|goaltender|striker|playoff\w*|nfl|nba|nhl|mlb|ncaa|franchise|roster|lineup|innings?|home run|penalty|referee|free agent|sports network|training camp|preseason|postseason)\b", t))
    mid = set(re.findall(r"\b(?:team|teams|season|game|games|fans|players?|club|league|match|tournament|medal|halftime|victory|defeat|win|loss|final|semi-?final|stadium|arena|jersey|draft)\b", t))
    fin = set(re.findall(r"\b(?:shares|stock|earnings|revenue|percent|billion|million|merger|acquisition|investor\w*|sales|economy)\b", t))
    if len(strong) >= 1 and len(mid) >= 1:
        return 1
    if len(strong) >= 2:
        return 1
    if len(mid) >= 3 and len(fin) == 0:
        return 1
    return -1

def lf_world_agency_official(text):
    import re
    t = text.lower()
    agency = re.search(r"(?:^|\s)(?:ap|afp)\s+-|\bassociated press\b|\bcanadian press\b|\bnews agency\b|\bxinhua\b", t)
    gov = set(re.findall(r"\b(?:government|officials?|minister\w*|ministry|opposition|parliament|prime minister|president\w*|diplomat\w*|ambassador\w*|summit|sanctions?|treaty|ceasefire|militants?|insurgents?|rebels?|guerrilla\w*|military|forces|police|killed|killing\w*|blast|explosion|bomb\w*|gunmen|militia\w*|border|province|coalition|cabinet|ruling party|envoy|united nations|security council)\b", t))
    if agency and len(gov) >= 1:
        return 0
    if len(gov) >= 3:
        return 0
    return -1

def lf_business_deal_money(text):
    import re
    t = text.lower()
    money = re.search(r"\$\s?\d|\b\d+(?:\.\d+)?\s?(?:million|billion|mln|bn)\b|\b(?:million|billion) dollars", t)
    if not money:
        return -1
    strong = set(re.findall(r"\b(?:acquire\w*|acquisition\w*|merger\w*|buyout\w*|takeover\w*|bankrupt\w*|settle\w*|settlement|defraud\w*|proceeds|stake|dividend\w*|joint venture|subsidiary|filed for|refinanc\w*|stakeholder\w*)\b", t))
    weak = set(re.findall(r"\b(?:shares|stock|profit\w*|revenue\w*|quarterly|contract\w*|investor\w*|bid|bidder|lender\w*|creditor\w*|buy|sell|purchase\w*|deal\w*|earnings|unit)\b", t))
    if len(strong) >= 1:
        return 2
    if len(weak) >= 2:
        return 2
    return -1



def lf_world_diplomacy_rights(text):
    import re
    t = text.lower()
    dip = re.findall(r'\b(united nations|security council|foreign minister|diplomat|diplomatic|summit|peace talks|peace plan|treaty|sanctions|ambassador|embassy|envoy|delegation|bilateral|nato|european union|african union|arab league|international community)\b', t)
    rights = re.findall(r'\b(opposition leader|human rights|house arrest|activists?|dissident|democracy|junta|military government|sentenced|imprisoned|detained|crackdown|political prisoner|rights group|opposition party)\b', t)
    ctx = re.findall(r'\b(country|countries|government|president|prime minister|minister|official|leaders?|talks|agreement|border|region|international|foreign|state|nation|court|authorities)\b', t)
    if len(dip) >= 2 or len(rights) >= 2:
        return 0
    if (len(dip) == 1 or len(rights) == 1) and len(ctx) >= 2:
        return 0
    return -1

def lf_tech_consumer_electronics(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(dvd|hd-dvd|blu-ray|high-definition|high definition|digital camera|camcorder|plasma|flat-screen|lcd|mp3|ipod|handheld|gadget|video game|console|cell phone|handset|broadband|wireless|satellite radio|home entertainment|electronics|television)\b', t)
    techctx = re.findall(r'\b(technology|format|standard|device|devices|screen|display|player|recorder|manufacturer|consumer|digital|wireless|network|chip|chipmaker|gadget|electronics|video)\b', t)
    if len(strong) >= 2:
        return 3
    if len(strong) == 1 and len(techctx) >= 2:
        return 3
    return -1

def lf_business_quarterly_results(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(quarter|quarterly|fiscal|net income|net loss|earnings per share|same-store|operating income|gross margin|profit|revenue|sales|guidance|outlook)\b', t)
    weak = re.findall(r'\b(company|corp|inc|ltd|analyst|shares?|stock|billion|million|percent|results?)\b', t)
    money = re.search(r'[$€£]\d|\b\d+(\.\d+)?\s*(percent|million|billion)\b', t)
    if len(strong) >= 2 and (len(weak) >= 1 or money):
        return 2
    if len(set(strong)) >= 1 and len(set(weak)) >= 2 and money:
        return 2
    return -1

def lf_business_mortgage_housing(text):
    import re
    t = text.lower()
    terms = re.findall(r'\b(mortgage|mortgages|refinanc\w*|home loan|home loans|housing starts|home sales|existing home|new home|real estate|foreclosure|homeowners?|homebuyers?|property market|housing market|loan applications?)\b', t)
    finance = re.findall(r'\b(rate|rates|percent|interest|bank|lender|borrower|loan|loans|credit|debt|dollar|billion|million)\b', t)
    if len(terms) >= 2:
        return 2
    if len(terms) == 1 and len(finance) >= 2:
        return 2
    return -1

def lf_business_labor_employment(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(unemployment|payrolls?|layoffs?|job cuts?|hiring|workforce|wages?|labor union|employment|jobs report|plant closing)\b', t)
    labor = re.findall(r'\b(unemployment|payrolls?|layoffs?|lay off|job cuts?|hiring|workers?|workforce|wages?|salary|salaries|labor union|union|employment|job growth|jobs report|plant closing|factory jobs|benefits)\b', t)
    core_biz = re.findall(r'\b(company|companies|corp|corporation|firm|manufacturer|factory|industry|employers?|business|retailer|bank|stocks?|shares|profits?|revenue|merger|acquisition|ceo)\b', t)
    macro_biz = re.findall(r'\b(economy|economic|billion|million|percent|pct|growth|inflation|market|markets|trade|export|import|output|gdp)\b', t)
    if len(strong) == 0:
        return -1
    sports = re.findall(r'\b(nba|nfl|mlb|nhl|league|teams?|coach|players?|games?|season|tournament|championship|football|basketball|baseball|soccer|tennis|golf|olympics?|fans?|playoffs?|match)\b', t)
    politics = re.findall(r'\b(president|white house|congress|senate|senator|election|campaign|administration|governor|lawmakers?|parliament|prime minister|politician|political|democrat|republican)\b', t)
    if len(sports) >= 2 and len(core_biz) == 0:
        return -1
    if politics and len(core_biz) == 0:
        return -1
    if len(strong) >= 1 and len(labor) >= 2 and (len(core_biz) >= 1 or len(macro_biz) >= 2):
        return 2
    if len(strong) >= 2 and (len(core_biz) >= 1 or len(macro_biz) >= 1):
        return 2
    if len(strong) >= 1 and len(core_biz) >= 1 and len(macro_biz) >= 1:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_scoring_narrative, lf_tech_digital_hardware, lf_business_retail_consumer, lf_world_disaster_casualty, lf_business_market_debt, lf_tech_online_services, lf_sports_team_coach, lf_world_agency_official, lf_business_deal_money, lf_world_diplomacy_rights, lf_tech_consumer_electronics, lf_business_quarterly_results, lf_business_mortgage_housing, lf_business_labor_employment]
