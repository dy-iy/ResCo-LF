"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    """政府首脑、国际组织和外交活动。"""
    import re

    if re.search(r"\b(?:prime minister|foreign minister|parliament|presidential election|"
                 r"united nations|ambassadors?|diplomats?|peace talks)\b", text.lower()):
        return 0
    return ABSTAIN


def lf_world_conflict(text):
    """武装冲突和难民危机。"""
    import re

    if re.search(r"\b(?:troops|air ?strikes?|ceasefire|militants?|hostages?|"
                 r"civil war|refugees?|suicide bomb\w*)\b", text.lower()):
        return 0
    return ABSTAIN


def lf_sports_events(text):
    import re
    t = text.lower()
    geo = re.search(r"\b(?:military|troops|parade|regime|sanctions|nuclear|missile|invasion|earthquake|victims|refugees|coronavirus|covid|pandemic)\b", t)
    if re.search(r"\b(?:olympics?|world cup|grand slam)\b", t):
        if geo:
            return ABSTAIN
        return 1
    if re.search(r"\b(?:nfl|nba|mlb|nhl)\b", t) or re.search(r"\b(?:super bowl|world series|playoffs)\b", t):
        game = re.search(r"\b(?:game|games|season|players?|coach|touchdown|quarterback|championship|team|teams|roster|squad|inning|home run|basketball|hockey|football|scored|win|won|loss|match)\b", t)
        gov = re.search(r"\b(?:union|lockout|lawmakers?|congress|senate|legislation|lawsuits?|anthem|protest|donations?|leadership|company culture|brand|revenue|profit|employees?)\b", t)
        if gov and not game:
            return ABSTAIN
        return 1
    return ABSTAIN


def lf_sports_play(text):
    """运动项目、场上角色和得分方式。"""
    import re

    if re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|"
                 r"quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", text.lower()):
        return 1
    return ABSTAIN


def lf_business_companies(text):
    """企业经营和创业。"""
    import re

    if re.search(r"\b(?:ceos?|chief executive|entrepreneurs?|entrepreneurship|"
                 r"small business(?:es)?|business owners?|mergers?|corporate profits)\b", text.lower()):
        return 2
    return ABSTAIN


def lf_business_finance(text):
    """金融市场和宏观经济。"""
    import re

    if re.search(r"\b(?:wall street|stock market|share prices?|federal reserve|"
                 r"interest rates?|mortgages?|inflation|unemployment|minimum wage)\b", text.lower()):
        return 2
    return ABSTAIN


def lf_tech_devices(text):
    """消费电子产品和计算机技术。"""
    import re

    if re.search(r"\b(?:smartphones?|iphones?|android|laptops?|software|"
                 r"operating systems?|cybersecurity|artificial intelligence|virtual reality)\b", text.lower()):
        return 3
    return ABSTAIN


def lf_science_research(text):
    """科研发现和太空探索。"""
    import re

    if re.search(r"\b(?:scientists?|astronomers?|physicists?|researchers|"
                 r"nasa|astronauts?|spacecraft|galaxies|genome|fossils?)\b", text.lower()):
        return 3
    return ABSTAIN




def lf_business_market_consumer(text):
    import re
    t = text.lower()
    biz = {
        r"\beconom\w*\b": 2,
        r"\bmarkets?\b": 1,
        r"\bstocks?\b": 2,
        r"\binvestors?\b": 2,
        r"\bearnings\b": 2,
        r"\brevenues?\b": 2,
        r"\bprofit\w*\b": 2,
        r"\bsales\b": 1,
        r"\bconsumers?\b": 2,
        r"\bretail\w*\b": 2,
        r"\bhousing\b": 2,
        r"\bhome sales\b": 2,
        r"\boil prices?\b": 2,
        r"\bgas prices?\b": 2,
        r"\binflation\b": 2,
        r"\bunemployment\b": 2,
        r"\bjobs?\b": 1,
        r"\btax(?:es|ation)?\b": 1,
        r"\bdebt\b": 1,
        r"\b(?:trade|trading)\b": 1,
        r"\btariffs?\b": 2,
        r"\bwall street\b": 2,
        r"\bs&p\b": 2,
        r"\bnasdaq\b": 2,
        r"\bgdp\b": 2,
        r"\binterest rates?\b": 2,
        r"\bmergers?\b": 2,
        r"\bipos?\b": 2,
        r"\bbankrupt\w*\b": 2,
    }
    other = {
        r"\btouchdown\b": 3,
        r"\bquarterbacks?\b": 3,
        r"\bcoach(?:es)?\b": 2,
        r"\bgames?\b": 1,
        r"\bplayoffs?\b": 2,
        r"\bscientists?\b": 2,
        r"\bresearch(?:ers?)?\b": 2,
        r"\bnasa\b": 2,
        r"\bsoftware\b": 2,
        r"\binternet\b": 1,
        r"\bapps?\b": 1,
        r"\bsocial media\b": 1,
        r"\bsmartphones?\b": 2,
        r"\bcyber\w*\b": 2,
        r"\bhackers?\b": 2,
        r"\bmalware\b": 2,
        r"\bdata breach(?:es)?\b": 2,
        r"\btechnolog\w*\b": 1,
        r"\bdevices?\b": 1,
        r"\b(?:facebook|twitter|google|youtube|instagram|tiktok|linkedin)\b": 2,
        r"\bmilitary\b": 2,
        r"\btroops\b": 2,
        r"\bwar\b": 2,
        r"\bceasefire\b": 2,
        r"\belections?\b": 2,
        r"\bparliament\b": 2,
        r"\bdiplomats?\b": 2,
        r"\brefugees?\b": 2,
    }
    t2 = t.replace("cyber monday", " ")
    bscore = 0
    oscore = 0
    for p, wt in biz.items():
        if re.search(p, t2):
            bscore += wt
    for p, wt in other.items():
        if re.search(p, t2):
            oscore += wt
    if bscore >= 2 and bscore > oscore:
        return 2
    return ABSTAIN

def lf_tech_internet_platform(text):
    t = text.lower()
    terms = ["internet", "online", "website", "app", "social media", "software", "cyber", "privacy", "digital", "algorithm", "artificial intelligence", "robot", "data breach", "smartphone", "tech company", "silicon valley", "platform", "facebook", "twitter", "google"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 3
    if "social media" in t or "data breach" in t or "artificial intelligence" in t or "silicon valley" in t or "tech company" in t:
        return 3
    return -1

def lf_world_disaster(text):
    t = text.lower()
    disaster = ["earthquake", "hurricane", "typhoon", "flood", "wildfire", "volcano", "tsunami", "landslide", "magnitude", "disaster", "storm"]
    impact = ["killed", "injured", "death toll", "rescue", "evacuat", "struck", "hit", "hits"]
    d = False
    i = False
    for w in disaster:
        if w in t:
            d = True
    for w in impact:
        if w in t:
            i = True
    if d and i:
        return 0
    return -1

def lf_world_geopolitics(text):
    t = text.lower()
    terms = ["election", "president", "prime minister", "parliament", "government", "minister", "sanctions", "diplomatic", "treaty", "border", "protest", "refugee", "united nations", "nato", "summit", "coalition", "opposition", "coup", "troops", "foreign minister"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_business_workplace(text):
    t = text.lower()
    terms = ["leadership", "workplace", "employee", "manager", "career", "hiring", "boss", "productivity", "resume", "job interview", "company culture", "remote work", "work life", "entrepreneur", "small business"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 2
    return -1



def lf_world_foreign_incident(text):
    import re
    t = text.lower()
    geo = re.compile(r"\b(syria|syrian|iraq|iran|gaza|israel|palestin|ukraine|russia|kremlin|china|chinese|japan|korea|india|pakistan|afghanistan|nigeria|kenya|somalia|yemen|libya|egypt|turkey|france|french|germany|german|britain|british|spain|spanish|italy|italian|greece|mexico|brazil|venezuela|colombia|philippines|indonesia|thailand|myanmar|vietnam|australia|canada|south africa|zimbabwe|congo|sudan|ethiopia|lebanon|jordan|saudi|qatar|cuba|haiti|chile|argentina|peru|poland|hungary|sweden|norway|denmark|netherlands|belgium|switzerland|austria|portugal|ireland|scotland|new zealand|taiwan|hong kong|uganda|rwanda|tanzania|mali|niger|chad|cameroon|senegal|ghana|morocco|tunisia|algeria|bangladesh|sri lanka|nepal|cambodia|malaysia|singapore|fiji|moscow|beijing|tokyo|paris|berlin|madrid|rome|brussels|geneva|damascus|baghdad|tehran|kabul|kyiv|jerusalem|cairo|lagos|nairobi|johannesburg)\b")
    inc = re.compile(r"\b(killed|kills|dead|died|deaths|shooting|gunmen|bomb|bombing|blast|explosion|attack|attacks|airstrike|militant|militants|troops|soldiers|police said|authorities said|officials said|injured|wounded|clashes|protesters|refugee|refugees|evacuat|rescue|earthquake|flood|typhoon)\b")
    if geo.search(t) and inc.search(t):
        return 0
    return -1

def lf_world_intl_institutions(text):
    import re
    t = text.lower()
    strong = re.compile(r"\b(united nations|u\.n\.|security council|nato|european union|foreign minister|foreign ministry|prime minister|chancellor|summit|treaty|ceasefire|peace talks|diplomat|diplomats|embassy|ambassador|sanctions|human rights watch|amnesty international|international community|world leaders|nuclear weapons|atomic bomb|disarmament|nuclear ban)\b")
    geo = re.compile(r"\b(syria|iraq|iran|israel|gaza|ukraine|russia|china|japan|korea|india|pakistan|afghanistan|turkey|france|germany|britain|british|spain|italy|greece|mexico|brazil|venezuela|egypt|libya|nigeria|kenya|somalia|yemen|lebanon|jordan|saudi|qatar|cuba|haiti|philippines|indonesia|thailand|vietnam|myanmar|australia|canada|south africa|sudan|congo|ethiopia|zimbabwe|colombia|chile|argentina|peru|poland|hungary|sweden|norway|denmark|netherlands|belgium|switzerland|austria|portugal|ireland|scotland|new zealand|taiwan|hong kong|moscow|beijing|tokyo|paris|berlin|brussels|geneva|damascus|baghdad|tehran|kabul|kyiv|jerusalem|cairo)\b")
    hits = set(strong.findall(t))
    if len(hits) >= 2:
        return 0
    if len(hits) >= 1 and geo.search(t):
        return 0
    return -1

def lf_tech_science_lexicon(text):
    import re
    t = text.lower()
    strong = ["researchers", "scientists", "study published", "new study", "journal", "discovery", "discovered", "experiment", "nasa", "spacecraft", "telescope", "asteroid", "orbit", "space probe", "rocket", "quantum", "algorithm", "artificial intelligence", "machine learning", "software", "smartphone", "cybersecurity", "cyberattack", "encryption", "data breach", "hackers", "hacked", "robot", "robotics", "dna", "genome", "species", "fossil", "dinosaur", "vaccine", "clinical trial", "climate change", "greenhouse gas", "physics", "molecules", "protein", "neuroscience", "microbiome", "archaeolog", "satellite", "solar panel", "battery", "electric vehicle", "virtual reality", "drone"]
    mid = ["science", "scientific", "technology", "tech", "digital", "internet", "online", "university", "laboratory", "engineer", "engineers", "device", "devices", "chip", "chips", "processor", "sensor", "research", "data"]
    penalty = ["touchdown", "quarterback", "playoff", "coach", "election", "senate", "congress", "stock", "shares", "earnings", "investors", "wall street", "valuation"]
    sc = 0
    n_strong = 0
    for w in strong:
        if w in t:
            sc += 2
            n_strong += 1
    for w in mid:
        if w in t:
            sc += 1
    for w in penalty:
        if w in t:
            sc -= 3
    if sc >= 4 and n_strong >= 1:
        return 3
    return -1

def lf_sports_roster_moves(text):
    import re
    t = text.lower()
    fig = re.compile(r"\b(head coach|coach|quarterback|linebacker|shortstop|pitcher|point guard|goalkeeper|roster|mvp|all-star|hall of fame|rookie|free agent|draft pick|traded|trade deadline|contract extension|injured reserve|suspended|playoffs|postseason|regular season|training camp|preseason|teammate|teammates|franchise|stadium|fan base|yankees|lakers|cowboys)\b")
    league = re.compile(r"\b(nba|nfl|mlb|nhl|ncaa|premier league|la liga|serie a|world cup|olympics|super bowl|world series|stanley cup|championship|tournament|series tied|seed|bracket)\b")
    hits = set(fig.findall(t))
    if len(hits) >= 2:
        return 1
    if len(hits) >= 1 and league.search(t):
        return 1
    return -1



def lf_world_foreign_authority_incident(text):
    import re
    tl = text.lower()
    loc = re.search(r'\b(mexico|mexican|uk|britain|british|london|south africa|cape town|iran|iranian|iraq|syria|syrian|russia|russian|ukraine|china|chinese|japan|japanese|france|french|germany|german|israel|israeli|palestin\w*|turkey|turkish|afghanistan|afghan|pakistan|pakistani|india|indian|nigeria|kenya|brazil|venezuela|canada|australia|europe|european|asia|asian|africa|african|middle east)\b', tl)
    inc = re.search(r'\b(officials?|authorities|police|firefighters?|government|minister|president|prime minister|military|troops|killed|dead|injured|attack|blast|explosion|fire|flood|storm|earthquake|emergency|crisis|evacuat\w*|rescue|refugees?|border|airstrike|missile)\b', tl)
    if loc and inc:
        return 0
    return -1

def lf_tech_software_data_lex(text):
    import re
    tl = text.lower()
    strong = ["software", "app", "apps", "algorithm", "algorithms", "data", "cyber", "cybersecurity", "malware", "hacker", "hackers", "hacking", "encryption", "privacy", "cloud", "artificial intelligence", "machine learning", "neural", "robot", "robots", "robotics", "device", "devices", "smartphone", "smartphones", "android", "ios", "platform", "platforms", "online", "internet", "digital", "website", "websites", "computer", "computers", "chip", "chips", "semiconductor", "satellite", "spacecraft", "space", "nasa", "spacex", "scientist", "scientists", "research", "researchers", "physics", "particle physics", "biology", "chemistry", "genome", "dna", "climate"]
    weak = ["technology", "tech", "google", "apple", "microsoft", "facebook", "twitter", "social media", "study", "studies", "experiment", "experiments", "laboratory", "discovery", "discovered", "energy", "battery", "electric", "solar", "particle", "particles", "capsule", "thruster", "thrusters", "iss", "orbit", "planet", "moon", "mars"]
    score = 0
    for w in strong:
        if re.search(r'\b' + re.escape(w) + r'\b', tl):
            score += 2
    for w in weak:
        if re.search(r'\b' + re.escape(w) + r'\b', tl):
            score += 1
    if score >= 4:
        return 3
    return -1

def lf_business_labor_work_lex(text):
    import re
    tl = text.lower()
    strong = ["workers", "worker", "employees", "employee", "employer", "employers", "wages", "wage", "salary", "salaries", "hourly", "parental leave", "sick leave", "hiring", "layoffs", "laid off", "union", "labor", "labour", "workforce", "workplace", "staffing", "minimum wage", "pension", "retirement", "unemployment", "jobless"]
    weak = ["company", "companies", "benefits", "paid", "pay", "fired", "staff", "manager", "boss", "executive", "executives", "ceo", "jobs", "job"]
    score = 0
    for w in strong:
        if re.search(r'\b' + re.escape(w) + r'\b', tl):
            score += 2
    for w in weak:
        if re.search(r'\b' + re.escape(w) + r'\b', tl):
            score += 1
    if score >= 4:
        return 2
    return -1

def lf_business_personal_finance_lex(text):
    import re
    tl = text.lower()
    strong = ["spending", "borrowing", "debt", "credit", "loan", "loans", "mortgage", "rent", "bills", "inflation", "paycheck", "savings", "budget", "shoppers", "shopping", "retail", "retailer", "sale", "sales", "discount", "purchase", "purchases", "consumer", "consumers", "subscription", "fee", "fees", "price", "prices"]
    weak = ["cost", "costs", "income", "bill", "expensive", "cheap", "money", "pay", "paid", "buy", "buying", "bought", "deal", "deals", "store", "stores", "customer", "customers", "budgeting"]
    score = 0
    for w in strong:
        if re.search(r'\b' + re.escape(w) + r'\b', tl):
            score += 2
    for w in weak:
        if re.search(r'\b' + re.escape(w) + r'\b', tl):
            score += 1
    if score >= 4:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_market_consumer, lf_tech_internet_platform, lf_world_disaster, lf_world_geopolitics, lf_business_workplace, lf_world_foreign_incident, lf_world_intl_institutions, lf_tech_science_lexicon, lf_sports_roster_moves, lf_world_foreign_authority_incident, lf_tech_software_data_lex, lf_business_labor_work_lex, lf_business_personal_finance_lex]
