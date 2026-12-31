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
    strong = r'\b(?:nasa|spacecraft|mars rover|stem cells?|genome|telescope|astronomers?|space station|asteroid|comet|hubble|quantum|solar system|space probe|space telescope|particle physics)\b'
    if re.search(strong, t):
        return 3
    weak_terms = (
        r'\bsatellites?\b', r'\bscientists?\b', r'\bresearchers?\b', r'\bspace\b',
        r'\bmars\b', r'\bmoon\b', r'\bgenetic', r'\bcloning\b', r'\bfossils?\b',
        r'\bspecies\b', r'\bdiscover(?:y|ies|ed)\b', r'\bexperiments?\b',
        r'\bphysics\b', r'\bbiology\b', r'\bchemistry\b', r'\bvaccines?\b',
        r'\bgenes?\b', r'\bclimate\b', r'\bhabitats?\b', r'\bextinct\b'
    )
    hits = 0
    for p in weak_terms:
        if re.search(p, t):
            hits += 1
    if hits < 2:
        return ABSTAIN
    biz = r'\b(?:takeover|acquisition|merger|shares|stock|stocks|profits?|revenues?|earnings|ceo|chief executive|ipo|analyst|corp|inc|ltd|plc|companies|company|deal|sales)\b'
    if re.search(biz, t):
        return ABSTAIN
    return 3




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
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'dividend', 'ipo', 'quarterly']
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'acquisition', 'merger', 'buyout', 'stake', 'quarterly', 'dividend', 'analyst', 'chief executive', 'board of directors', 'takeover']
    s = sum(1 for w in strong if w in t)
    n = sum(1 for w in terms if w in t)
    if (s >= 1 and n >= 2) or n >= 4:
        return 2
    return -1

def lf_business_reuters_ticker(text):
    t = text.lower()
    if ('investor.reuters.com' in t) or ('fullquote.aspx' in t) or ('quickinfo' in t):
        return 2
    if ('ticker=' in t) and (('stocks' in t) or ('shares' in t) or ('nasdaq' in t) or ('nyse' in t)):
        return 2
    return -1



def lf_sports_score_result_pattern(text):
    import re
    t = text.lower()
    if re.search(r'\bscored\s+\d+\s+(?:points|runs|goals|rebounds|assists)\b', t):
        return 1
    tokens = set(re.findall(r'[a-z]+', t))
    ctx_words = {'game','season','team','league','points','victory','win','coach','football','basketball','baseball','hockey','inning','innings','touchdown','quarterback','pitcher','pitched','match','tournament','playoff','playoffs','overtime','halftime','rebounds','assists','goals','runs','homered','shutout','doubleheader'}
    ctx = len(tokens & ctx_words)
    if ctx < 2:
        return -1
    if re.search(r'\b(?:victory|win|loss|defeat|wins|losses)\s+(?:over|against)\b', t):
        return 1
    if re.search(r'\b(?:defeated|beat|beats|edged|topped|routed)\b', t):
        return 1
    if re.search(r'\b\d{1,3}\s*-\s*\d{1,3}\b', t):
        return 1
    if re.search(r'\b(?:overtime|halftime|final score|season opener|game-tying|game-winning)\b', t):
        return 1
    return -1

def lf_scitech_consumer_digital_lexicon(text):
    import re
    t = text.lower()
    tokens = set(re.findall(r'[a-z0-9]+', t))
    strong_phrases = (
        'video game', 'video games', 'game console', 'game consoles',
        'handheld', 'optical disc', 'dvd', 'operating system',
        'search engine', 'web browser', 'mobile phone', 'cell phone',
        'digital camera', 'broadband', 'wireless', 'semiconductor',
        'microprocessor', 'chipmaker', 'chip making', 'open source',
        'open-source', 'social network', 'instant messaging', 'mp3 player',
        'flat screen', 'high definition'
    )
    phrase_score = 0
    phrase_hits = 0
    for p in strong_phrases:
        if p in t:
            phrase_score += 3
            phrase_hits += 1
    high = {
        'microsoft': 3, 'linux': 3, 'unix': 3, 'intel': 2, 'amd': 2,
        'nvidia': 2, 'cisco': 2, 'google': 3, 'yahoo': 3, 'sony': 2,
        'toshiba': 2, 'nintendo': 3, 'samsung': 2, 'motorola': 2, 'nokia': 2,
        'browser': 2, 'browsers': 2, 'website': 2, 'websites': 2, 'web': 2,
        'online': 1, 'digital': 1, 'semiconductor': 2, 'microprocessor': 2,
        'chip': 1, 'chips': 1, 'robot': 2, 'robots': 2, 'satellite': 2,
        'spacecraft': 2, 'genome': 2, 'gadget': 2, 'device': 1, 'devices': 1,
        'console': 2, 'consoles': 2, 'disc': 1, 'optical': 1, 'kernel': 2,
        'server': 1, 'desktop': 2, 'laptop': 2, 'laptops': 2, 'pda': 2,
        'gps': 2, 'camera': 1, 'cameras': 1, 'music': 1, 'chipmaking': 2
    }
    medium = {
        'technology': 2, 'technologies': 2, 'tech': 2, 'users': 2,
        'user': 1, 'version': 1, 'download': 2, 'downloads': 2,
        'downloaded': 2, 'streaming': 2, 'network': 1, 'networks': 1,
        'communications': 1, 'processor': 2, 'processors': 2, 'memory': 1,
        'storage': 1, 'hardware': 2, 'platform': 1, 'platforms': 1,
        'application': 1, 'applications': 1, 'program': 1, 'programs': 1,
        'code': 1, 'developer': 1, 'developers': 1, 'startup': 1,
        'research': 1, 'researchers': 1, 'scientists': 1, 'scientist': 1,
        'space': 2, 'mars': 1, 'moon': 1, 'galaxy': 1, 'genetic': 2,
        'genetics': 2, 'dna': 2, 'cloning': 2
    }
    negative = {
        'shares': -1, 'stock': -1, 'stocks': -1, 'profit': -1,
        'profits': -1, 'earnings': -1, 'revenue': -1, 'revenues': -1,
        'sales': -1, 'sold': -1, 'billion': -1, 'million': -1,
        'company': -1, 'companies': -1, 'corp': -1, 'corporation': -1,
        'inc': -1, 'ltd': -1, 'chief': -1, 'executive': -1, 'ceo': -1,
        'investors': -1, 'bankruptcy': -2, 'merger': -1, 'acquisition': -1,
        'deal': -1, 'sale': -1, 'market': -1, 'prices': -1, 'killed': -2,
        'military': -2, 'troops': -2, 'police': -2, 'government': -1,
        'minister': -1, 'president': -1, 'coach': -2, 'team': -2,
        'game': -1, 'season': -2, 'player': -2, 'players': -2,
        'league': -2, 'victory': -2
    }
    score = phrase_score
    hits = phrase_hits
    for w, v in high.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in medium.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in negative.items():
        if w in tokens:
            score += v
    if hits >= 2 and score >= 4:
        return 3
    return -1

def lf_business_deal_finance_lexicon(text):
    import re
    t = text.lower()
    tokens = set(re.findall(r'[a-z0-9]+', t))
    high = {
        'acquisition': 3, 'acquisitions': 3, 'acquire': 2, 'acquires': 2,
        'acquired': 2, 'merger': 3, 'mergers': 3, 'buyout': 3, 'takeover': 3,
        'stake': 2, 'divest': 2, 'divestiture': 2, 'subsidiary': 2,
        'revenue': 2, 'revenues': 2, 'profit': 2, 'profits': 2,
        'earnings': 2, 'sales': 2, 'shares': 2, 'stock': 2, 'investors': 2,
        'bankruptcy': 3, 'restructuring': 2, 'layoffs': 2, 'quarterly': 2,
        'fiscal': 2, 'ceo': 2, 'cfo': 2, 'purchase': 2, 'purchased': 2,
        'acquiring': 2, 'sale': 2, 'sold': 1
    }
    medium = {
        'company': 1, 'companies': 1, 'corp': 1, 'corporation': 1, 'inc': 1,
        'ltd': 1, 'firm': 1, 'business': 1, 'enterprise': 1, 'unit': 1,
        'division': 1, 'deal': 1, 'contract': 1, 'client': 1, 'customer': 1,
        'board': 1, 'executive': 1, 'market': 1, 'quarter': 1, 'billion': 1,
        'million': 1, 'growth': 1, 'price': 1, 'prices': 1, 'cost': 1,
        'costs': 1
    }
    negative = {
        'killed': -2, 'military': -2, 'troops': -2, 'police': -2,
        'government': -2, 'minister': -2, 'iraq': -2, 'bomb': -2,
        'coach': -2, 'team': -2, 'game': -1, 'season': -2, 'player': -2,
        'players': -2, 'league': -2, 'victory': -2, 'video': -2,
        'console': -2, 'handheld': -2, 'dvd': -2
    }
    score = 0
    hits = 0
    for w, v in high.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in medium.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in negative.items():
        if w in tokens:
            score += v
    if 'per cent' in t or 'percent' in t:
        score += 1
        hits += 1
    if 'chief executive' in t:
        score += 2
        hits += 1
    if 'joint venture' in t:
        score += 3
        hits += 1
    if 'chapter 11' in t:
        score += 3
        hits += 1
    if 'stock market' in t:
        score += 2
        hits += 1
    if 'cost cutting' in t or 'cost-cutting' in t:
        score += 2
        hits += 1
    if 'market share' in t:
        score += 2
        hits += 1
    if hits >= 2 and score >= 4:
        return 2
    return -1

def lf_sports_personnel_lexicon(text):
    import re
    t = text.lower()
    tokens = set(re.findall(r'[a-z0-9]+', t))
    strong = {
        'coach': 2, 'coaches': 2, 'manager': 2, 'pitcher': 2, 'quarterback': 2,
        'outfielder': 2, 'catcher': 2, 'shortstop': 2, 'defenseman': 2,
        'goalkeeper': 2, 'roster': 2, 'rookie': 2, 'franchise': 2, 'waivers': 2,
        'bullpen': 2, 'lineup': 2, 'midfielder': 2, 'striker': 2, 'touchdown': 2,
        'rebounds': 2
    }
    medium = {
        'signed': 1, 'fired': 1, 'hired': 1, 'contract': 1, 'trade': 1,
        'traded': 1, 'draft': 1, 'injured': 1, 'injury': 1, 'bench': 1,
        'starting': 1, 'veteran': 1, 'owner': 1, 'offer': 1, 'extension': 1,
        'free': 1, 'agent': 1, 'deal': 1, 'reserve': 1, 'disabled': 1
    }
    teams = {
        'yankees': 1, 'mets': 1, 'dodgers': 1, 'lakers': 1, 'celtics': 1,
        'knicks': 1, 'packers': 1, 'patriots': 1, 'cowboys': 1, 'steelers': 1,
        'broncos': 1, '49ers': 1, 'seahawks': 1, 'raiders': 1, 'chargers': 1,
        'sox': 1
    }
    negative = {
        'company': -1, 'corp': -1, 'inc': -1, 'percent': -1, 'billion': -1,
        'million': -1, 'shares': -1, 'stock': -1, 'profit': -1, 'sales': -1,
        'revenue': -1, 'investors': -1, 'bankruptcy': -1, 'market': -1,
        'wto': -1, 'tariff': -1, 'sanctions': -1, 'government': -1,
        'minister': -1, 'president': -1, 'military': -1, 'killed': -1,
        'police': -1, 'troops': -1, 'iraq': -1, 'video': -1, 'dvd': -1
    }
    score = 0
    hits = 0
    for w, v in strong.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in medium.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in teams.items():
        if w in tokens:
            score += v
            hits += 1
    for w, v in negative.items():
        if w in tokens:
            score += v
    if 'free agent' in t:
        score += 2
        hits += 1
    if 'disabled list' in t or 'injured reserve' in t:
        score += 2
        hits += 1
    if hits >= 2 and score >= 3:
        return 1
    return -1

def lf_business_trade_policy_lexicon(text):
    import re
    t = text.lower()
    strong_phrases = (
        'world trade organization','world trade organisation','wto',
        'anti-dumping','antidumping','trade sanctions','trade sanction',
        'trade dispute','trade talks','trade agreement','free trade',
        'trade deficit','trade surplus','trade representative',
        'commerce department','import quotas','export subsidies',
        'trade barriers','trade barrier','trade war','dumping',
        'tariff','tariffs'
    )
    phrase_hits = 0
    for p in strong_phrases:
        if p in t:
            phrase_hits += 1
    if phrase_hits == 0:
        return -1
    tokens = set(re.findall(r'[a-z]+', t))
    trade_terms = {
        'trade','trades','trading','import','imports','export','exports',
        'tariff','tariffs','sanctions','sanction','dumping','subsidies',
        'subsidy','quota','quotas','customs','wto','commerce','shipments',
        'goods','commodity','commodities','currency','currencies','dollar',
        'euro','yen','exchange','market','markets','investors','stocks',
        'shares','oil','crude','prices','economy','economic','growth',
        'inflation','recession','gdp'
    }
    business_terms = {
        'company','corp','inc','ltd','firm','profit','earnings','revenue',
        'sales','billion','million','chief','executive','ceo','investors',
        'shares','stock','bankruptcy','quarter','fiscal','acquisition',
        'merger','deal','sale','purchase'
    }
    conflict_terms = {
        'killed','troops','military','bomb','war','violence','police',
        'iraq','minister','president','government','parliament','nuclear'
    }
    trade_hits = len(tokens & trade_terms)
    bus_hits = len(tokens & business_terms)
    conflict_hits = len(tokens & conflict_terms)
    if (trade_hits >= 2 or bus_hits >= 2) and conflict_hits <= 1:
        return 2
    return -1



def lf_world_un_disaster_conflict_lexicon(text):
    import re
    t = text.lower()
    strong = [r'\bkilled\b', r'\bkilling\b', r'\bdeath toll\b', r'\bdead\b', r'\bwounded\b', r'\binjured\b', r'\bfloods?\b', r'\blandslide', r'\bearthquake\b', r'\bquake\b', r'\bstorm\b', r'\bdisaster\b', r'\brefugees?\b', r'\bun workers\b', r'\bunited nations\b', r'\bsecurity council\b', r'\bpeacekeepers?\b', r'\bmilitants?\b', r'\binsurgents?\b', r'\btroops\b', r'\bforces\b', r'\bmilitary\b', r'\barmy\b', r'\bceasefire\b', r'\bcivil war\b', r'\brebels?\b', r'\bbomb', r'\bexplosion\b', r'\bhostage', r'\bsudan\b', r'\biraq\b', r'\bbaghdad\b', r'\bafghanistan\b', r'\bafghan\b']
    context = [r'\bgovernment\b', r'\bofficials?\b', r'\bminister\b', r'\bpresident\b', r'\bpolice\b', r'\bsecurity\b', r'\bforeign\b', r'\bnorthern\b', r'\bsouthern\b', r'\bprovince\b', r'\bcity\b', r'\bpeople\b', r'\bworkers?\b', r'\battack\b', r'\bviolence\b', r'\bconflict\b']
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    c = 0
    for p in context:
        if re.search(p, t):
            c += 1
    if s >= 2 or (s >= 1 and c >= 1):
        return 0
    return -1

def lf_scitech_online_media_digital_lexicon(text):
    import re
    t = text.lower()
    core = [r'\bonline\b', r'\bweb\b', r'\bwebsite\b', r'\bweb site\b', r'\bspam\b', r'\bemail\b', r'\be-mail\b', r'\bmobile\b', r'\bcell phone\b', r'\bwireless\b', r'\bbroadband\b', r'\bdigital\b', r'\bvideo game\b', r'\bgame console\b', r'\bplaystation\b', r'\bxbox\b', r'\bnintendo\b', r'\bonline media\b', r'\bsecurity problem\b', r'\bvirus\b', r'\bhacker\b', r'\bserver\b', r'\bbrowser\b', r'\bversion\b', r'\btechnology\b', r'\bsatellite\b', r'\bspace\b', r'\brobot\b', r'\bresearchers\b']
    context = [r'\bmedia\b', r'\bnews\b', r'\bgroup\b', r'\bcompany\b', r'\bservice\b', r'\bservices\b', r'\busers?\b', r'\bsecurity\b', r'\bnetwork\b', r'\bsystem\b', r'\bdata\b', r'\bprovider\b', r'\bplatform\b', r'\bdevice\b']
    c = 0
    for p in core:
        if re.search(p, t):
            c += 1
    k = 0
    for p in context:
        if re.search(p, t):
            k += 1
    if c >= 2 or (c >= 1 and k >= 1):
        return 3
    return -1

def lf_business_retail_consumer_lexicon(text):
    import re
    t = text.lower()
    strong = [r'\bretail(?:er|ers|ing)?\b', r'\bshoppers?\b', r'\bholiday shopping\b', r'\bconsumer spending\b', r'\bwal-mart\b', r'\bwal mart\b', r'\bsales forecast\b', r'\bdiscount(?:s|ed)?\b', r'\bmerchandis', r'\bblack friday\b', r'\bthanksgiving\b', r'\bk-mart\b', r'\bsears\b', r'\bjc penney\b', r'\bhome depot\b']
    medium = [r'\bstore(?:s)?\b', r'\bsales\b', r'\bconsumer\b', r'\bprices?\b', r'\bspending\b', r'\bholiday\b', r'\bnovember\b', r'\bdecember\b', r'\bquarter\b', r'\bseason\b']
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    m = 0
    for p in medium:
        if re.search(p, t):
            m += 1
    if s >= 2 or (s >= 1 and m >= 1):
        return 2
    return -1

def lf_business_macro_indicators_lexicon(text):
    import re
    t = text.lower()
    strong = [r'\binflation\b', r'\bunemployment\b', r'\bjobless\b', r'\bpayrolls?\b', r'\bgdp\b', r'\bgross domestic product\b', r'\bfederal reserve\b', r'\bcentral bank\b', r'\binterest rates?\b', r'\bbudget deficit\b', r'\btrade deficit\b', r'\bconsumer confidence\b', r'\bconsumer price index\b', r'\bproducer price index\b', r'\beconomic growth\b', r'\brecession\b', r'\bfactory orders\b', r'\bindustrial production\b', r'\bdurable goods\b', r'\btrade surplus\b', r'\bcurrent account\b']
    medium = [r'\beconomy\b', r'\beconomic\b', r'\bprices?\b', r'\bdollar\b', r'\bexports?\b', r'\bimports?\b', r'\bmanufacturing\b', r'\boutput\b', r'\bgrowth\b', r'\bjobs\b', r'\bemployment\b', r'\bwages\b', r'\brates?\b', r'\bdeficit\b', r'\bsurplus\b']
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    m = 0
    for p in medium:
        if re.search(p, t):
            m += 1
    if s >= 2 or (s >= 1 and m >= 1):
        return 2
    return -1

def lf_business_housing_mortgage_lexicon(text):
    import re
    t = text.lower()
    strong = [r'\bmortgage(?:s|d)?\b', r'\brefinanc', r'\bhome loan', r'\bhome sales\b', r'\bexisting home', r'\bnew home sales\b', r'\bhousing starts\b', r'\breal estate\b', r'\bforeclosur', r'\bfannie mae\b', r'\bfreddie mac\b', r'\bhome builder']
    medium = [r'\bloan applications\b', r'\badjustable-rate\b', r'\bfixed-rate\b', r'\binterest rate', r'\bhousing market\b', r'\bhome construction\b', r'\bresidential\b', r'\bdelinquenc', r'\bhome prices?\b', r'\bhousing\b', r'\bloan\b', r'\brate\b']
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    m = 0
    for p in medium:
        if re.search(p, t):
            m += 1
    if s >= 1 or m >= 2:
        return 2
    return -1



def lf_sports_competition_lexicon(text):
    t = text.lower()
    strong = ["coach","cup","league","victory","champions","championship","semifinal","tournament","match","playoff","quarterback","pitcher","goalkeeper","striker","midfielder","touchdown","home run","nba","nfl","mlb","nhl","fifa","uefa","grand slam","world series","super bowl","stanley cup","fed cup","davis cup","world cup"]
    weak = ["team","game","win","season","final","night","player","score","points","sunday","saturday","monday","friday","field","court","ball","club","sport","sports","played","beats","defeated","lost","fans"]
    s = sum(1 for w in strong if w in t)
    w = sum(1 for w in weak if w in t)
    if s >= 1 and (3*s + w) >= 5:
        return 1
    return -1

def lf_business_energy_company_lexicon(text):
    t = text.lower()
    strong = ["oil","barrel","billion","merger","acquisition","profit","revenue","earnings","shares","stock","corp","inc.","percent","prices","securities","fund","economy","financial","drug","energy","gas","bank"]
    weak = ["company","deal","market","york","reuters","said","million","quarter","investors","trade"]
    s = sum(1 for w in strong if w in t)
    w = sum(1 for w in weak if w in t)
    if s >= 1 and (2*s + w) >= 4:
        return 2
    return -1

def lf_scitech_science_media_lexicon(text):
    t = text.lower()
    strong = ["microsoft","video","music","space","scientists","technology","pc","wireless","broadband","cell phone","gadget","website","web site","blog","virus","chip","processor","robot","satellite","spacecraft","telescope","digital camera","mp3","dvd","linux","windows","apple","google","yahoo","aol","amazon","ebay","nanotechnology","genome","dna","protein","planet","mars","moon","orbit","launch","researchers"]
    weak = ["online","service","users","web","network","device","cell","phone","screen","security","research","study","experts","data","file","download","email","e-mail","browser","server","digital","firm","company"]
    s = sum(1 for w in strong if w in t)
    w = sum(1 for w in weak if w in t)
    if s >= 1 and (2*s + w) >= 4:
        return 3
    return -1

def lf_sports_match_report_pattern(text):
    import re
    t = text.lower()
    terms = ["game","team","season","league","cup","match","coach","player","win","victory","champions","final","playoff","score","points","sunday","saturday","night","fans"]
    s = sum(1 for w in terms if w in t)
    report = ("ap -" in t) or ("sports network" in t) or ("associated press" in t)
    action = re.search(r'\b(beat|beats|defeated|won|win|lost|loss|scored|suspended|injured|signed|traded|fired|routed|edged)\b', t)
    if report and s >= 2 and action:
        return 1
    return -1

def lf_business_corporate_money_pattern(text):
    import re
    t = text.lower()
    firm = re.search(r'\b(inc\.?|corp\.?|corporation|company|ltd\.?|holdings?|group|firm|bank)\b', t)
    action = re.search(r'\b(said|announced|agreed|plans?|buy|buys|bought|sell|sells|sold|acquire|acquisition|merger|deal|earnings|profit|revenue|shares|stock|quarter|bid|offer|investment)\b', t)
    money = re.search(r'(\$\s*\d|\b\d+(\.\d+)?\s*(million|billion|percent|pct)\b)', t)
    if firm and action and money:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_business_reuters_ticker, lf_sports_score_result_pattern, lf_scitech_consumer_digital_lexicon, lf_business_deal_finance_lexicon, lf_sports_personnel_lexicon, lf_business_trade_policy_lexicon, lf_world_un_disaster_conflict_lexicon, lf_scitech_online_media_digital_lexicon, lf_business_retail_consumer_lexicon, lf_business_macro_indicators_lexicon, lf_business_housing_mortgage_lexicon, lf_sports_competition_lexicon, lf_business_energy_company_lexicon, lf_scitech_science_media_lexicon, lf_sports_match_report_pattern, lf_business_corporate_money_pattern]
