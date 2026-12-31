"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    """政府首脑、国际组织和外交活动。"""
    import re
    t = text.lower()
    if re.search(r"\b(?:foreign minister|peace talks|diplomats?|united nations(?! foundation)|presidential election)\b", t):
        if re.search(r"\b(?:bailout|euro zone|eurozone|stock|shareholders|revenue|earnings|sales|marketing|olympic|nfl|nba|social media|digital diplomacy)\b", t):
            return ABSTAIN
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
    """职业联赛和大型赛事。"""
    import re

    if re.search(r"\b(?:nfl|nba|mlb|nhl|olympics?|world cup|super bowl|"
                 r"world series|grand slam|playoffs)\b", text.lower()):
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




def lf_world_geopol_lex(text):
    import re
    t = text.lower()
    geo = ['north korea','south korea','korea','kim jong','missile','missiles','nuclear','sanctions','rohingya','myanmar','refugee','refugees','troops','airstrike','airstrikes','ceasefire','border','united nations','nato','embassy','asylum','migrants','syria','iran','iraq','afghanistan','russia','ukraine','israel','palestinian','palestinians','gaza','yemen','libya','brexit','kremlin','taliban','prime minister','foreign minister','human rights','peace talks','military']
    inst = ['officials','authorities','government','president','minister','parliament','army','court','leader','spokesman','spokesperson','statement','summit','talks','diplomat','diplomatic','policy','killed','amid','country','countries','nation','international','security','defense','defence','forces','crisis','sanctions','weapons','voted']
    g = 0
    for w in geo:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            g += 1
    i = 0
    for w in inst:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            i += 1
    if g >= 2:
        return 0
    if g >= 1 and i >= 1:
        return 0
    return ABSTAIN

def lf_scitech_science_tech_lex(text):
    import re
    t = text.lower()
    sci_hi = ['science','scientific','scientist','scientists','new study','study finds','study suggests','discovery','discovered','species','evolution','dna','genes','genetic','genome','brain','neuroscience','fossils','fossil','archaeology','universe','galaxy','planet','asteroid','telescope','nasa','spacecraft','space station','biology','chemistry','physics','quantum','laboratory','experiments','experiment','vaccine','bacteria','molecules','extinction','ancient','outer space']
    sci_lo = ['study','studies','research','earth','humans','medicine','medical','disease','cancer','cells','immune','brain surgery']
    tech_hi = ['facebook','google','apple','microsoft','twitter','software','apps','app','algorithm','algorithms','cyber','cybersecurity','hacked','hacker','hackers','data breach','artificial intelligence','robots','robot','virtual reality','smartphone','smartphones','gadgets','gadget','devices','device','satellite','spacex','self-driving','video game','video games','computers','computer','machine learning','cryptocurrency','bitcoin','social network']
    tech_lo = ['technology','tech','internet','online','digital','website','web','platform','social media']
    sh = 0
    for w in sci_hi:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            sh += 1
    sl = 0
    for w in sci_lo:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            sl += 1
    th = 0
    for w in tech_hi:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            th += 1
    tl = 0
    for w in tech_lo:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            tl += 1
    if sh + th >= 2:
        return 3
    if sh + th >= 1 and sl + tl >= 1:
        return 3
    return ABSTAIN

def lf_business_commerce_lex(text):
    import re
    t = text.lower()
    prof = r'women in business|in business:|q&a with|founder of (?:the )?(?:company|firm|ltd|brand)|co-founder of|entrepreneur|startups|startup|start-up|small business|business owner|sole owner|managing director|franchise|business plan'
    if re.search(prof, t) and 'business' in t:
        return 2
    terms = ['market','markets','customers','customer','clients','consumers','consumer','revenue','profits','profit','sales','brands','advertising','marketing','retail','retailers','trade','tariff','tariffs','budget','debt','loans','mortgage','credit','investment','investments','investors','shares','stock','stocks','merger','acquisitions','wall st','wall street','federal reserve','interest rates','inflation','currency','real estate','prices','costs','spending','tax','taxes','corporate','earnings','business','companies','company','firms','employers']
    hits = 0
    for w in terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 2:
        return 2
    return ABSTAIN

def lf_business_workforce_lex(text):
    import re
    t = text.lower()
    if 'steve jobs' in t:
        return ABSTAIN
    terms = ['jobs','workers','worker','employees','employee','employers','employer','hiring','hired','layoffs','layoff','laid off','wages','wage','salaries','salary','unemployment','workforce','labor','labour','pensions','pension','retirement','minimum wage','overtime','contractors','freelancers','workplace','interns','internship','paycheck','paychecks','job market','job growth','labor market','severance','recruiting','recruiters','vocational','hiring freeze','full-time','part-time','staffing']
    hits = 0
    for w in terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 2:
        return 2
    return ABSTAIN

def lf_world_protest_rights(text):
    import re
    t = text.lower()
    if not re.search(r"\b(protest|protests|protesters|protesting|demonstrators|demonstration|demonstrations|unrest|crackdown|uprising|riot|riots|marched|activists|activist)\b", t):
        return ABSTAIN
    if re.search(r"\b(authorities|officials|police|army|military|troops|government|killed|killing|murder|murdered|raped|arrested|detained|jailed|rights|violence|violent|curfew|parliament|minister|court|sentenced|bombing|shooting|terrorism|terrorist)\b", t):
        return 0
    return ABSTAIN



def lf_business_opinion_long_lex(text):
    import re
    t = text.lower()
    lex = ["economy", "economic", "business", "market", "markets", "financial", "finance", "bank", "banks", "industry", "company", "companies", "jobs", "workers", "money", "tax", "taxes", "debt", "budget", "trade", "investment", "investors", "prices", "price", "inflation", "wages", "profit", "profits", "revenue", "consumer", "consumers", "oil", "energy", "housing", "capitalism", "inequality", "poverty", "wealth", "recession", "gdp", "federal reserve", "interest rates", "stock market", "wall street", "tariffs", "spending", "deficit", "unemployment"]
    other = ["game", "team", "player", "coach", "touchdown", "playoffs", "quarterback", "facebook", "google", "apple", "smartphone", "algorithm", "privacy", "robot", "nasa", "spacex", "killed", "injured", "attack", "police", "shooting", "storm", "earthquake"]
    h = sum(1 for w in lex if re.search(r"\b" + w + r"\b", t))
    s = sum(1 for w in other if re.search(r"\b" + w + r"\b", t))
    q = t.count("?")
    fp = len(re.findall(r"\b(i|we|my|our|us)\b", t))
    if h >= 2 and s <= 1 and (q >= 2 or fp >= 2 or len(t) >= 170):
        return 2
    return -1

def lf_scitech_platform_culture_lex(text):
    import re
    t = text.lower()
    tech = ["facebook", "google", "twitter", "apple", "microsoft", "youtube", "instagram", "snapchat", "amazon", "netflix", "smartphone", "smartphones", "app", "apps", "online", "internet", "website", "websites", "web", "digital", "privacy", "users", "user", "algorithm", "algorithms", "social media", "platform", "streaming", "cyber", "software", "robot", "robots", "artificial intelligence", "virtual reality", "tech", "technology", "technologies", "gadget", "gadgets", "device", "devices", "screen", "screens", "email", "browser", "wifi", "wireless", "data", "selfie", "viral", "meme", "memes"]
    cult = ["museum", "ancient", "archaeology", "archaeologists", "fossil", "fossils", "evolution", "species", "dinosaur", "artifacts", "prehistoric", "ancestors", "human history"]
    neg = ["touchdown", "playoffs", "quarterback", "coach", "roster", "dunk", "killed", "injured", "earthquake", "shooting", "attack", "authorities", "officials", "parliament", "election", "investors", "earnings", "merger"]
    a = sum(1 for w in tech if re.search(r"\b" + w + r"\b", t))
    b = sum(1 for w in cult if re.search(r"\b" + w + r"\b", t))
    n = sum(1 for w in neg if re.search(r"\b" + w + r"\b", t))
    score = a + b - 2 * n
    if score >= 2 and (a + b) >= 2 and n <= 1:
        return 3
    return -1

def lf_world_casualty_auth_pattern(text):
    import re
    t = text.lower()
    cas = ["killed", "injured", "died", "dead", "missing", "death", "deaths", "murder", "murdered", "shooting", "stabbing", "attack", "blast", "bombing", "explosion", "earthquake", "flood", "floods", "storm", "typhoon", "hurricane", "capsize", "capsized", "capsizes", "crash", "collapsed", "fatal", "wounded", "rescued", "evacuated", "victims", "victim"]
    auth = ["authorities", "officials", "police", "arrested", "arrest", "charged", "investigators", "prosecutors", "soldiers", "troops", "military", "government", "minister", "president", "suspect", "suspects"]
    c = sum(1 for w in cas if re.search(r"\b" + w + r"\b", t))
    a = sum(1 for w in auth if re.search(r"\b" + w + r"\b", t))
    if c >= 1 and a >= 1 and c + a >= 2 and len(t) >= 40:
        return 0
    return -1

def lf_business_consumer_prices_lex(text):
    import re
    t = text.lower()
    pos = ["consumer", "consumers", "retail", "retailer", "retailers", "prices", "price", "inflation", "cost", "costs", "shoppers", "shopping", "brand", "brands", "advertising", "marketing", "customers", "customer", "subscription", "subscriptions", "fee", "fees", "tax", "taxes", "wage", "wages", "rent", "profit", "profits", "revenue", "spending", "afford", "cheap", "expensive", "discount", "product", "products", "sale", "sales", "buy", "buying", "purchase", "purchases", "supermarket", "grocery", "restaurant", "chain"]
    biz = ["economy", "economic", "business", "company", "companies", "market", "markets", "financial", "bank", "banks", "industry", "jobs", "workers", "employment", "hiring", "investor", "investors", "investment", "stocks", "trade", "tariff", "tariffs", "lawsuit", "sued", "settlement", "merger", "acquisition"]
    neg = ["game", "team", "player", "coach", "touchdown", "playoffs", "facebook", "google", "apple", "smartphone", "scientists", "nasa", "spacex", "killed", "attack", "police", "shooting", "earthquake"]
    p = sum(1 for w in pos if re.search(r"\b" + w + r"\b", t))
    b = sum(1 for w in biz if re.search(r"\b" + w + r"\b", t))
    n = sum(1 for w in neg if re.search(r"\b" + w + r"\b", t))
    score = p + b - 2 * n
    if score >= 2 and (p + b) >= 2 and n <= 1:
        return 2
    return -1



def lf_sports_result_roster_lex(text):
    import re
    t = " " + text.lower() + " "
    strong = ["rookie", "touchdown", "quarterback", "home run", "dunk", "highlight reel", "roster", "playoff", "championship", "tournament", "grand slam", "mvp", "all-star", "ncaa", "athlete", "athletes", "coach", "fans", "player", "players", "debut", "undefeated", "streak", "goalkeeper", "innings", "wicket", "pitcher", "free throw", "three-pointer", "hat trick", "medal", "squad", "lineup"]
    weak = ["wins", "victory", "victories", "defeated", "season", "game", "games", "sports", "scored", "points", "league", "tennis", "golf", "basketball", "baseball", "hockey", "football", "team", "teams", "match", "matches", "semifinal", "quarterfinal", "finals", "draft"]
    s = 0
    for w in strong:
        if w in t:
            s += 1
    w2 = 0
    for w in weak:
        if w in t:
            w2 += 1
    if s >= 1 and w2 >= 1:
        return 1
    if s >= 2:
        return 1
    if w2 >= 3:
        return 1
    return -1

def lf_world_outbreak_disaster_lex(text):
    import re
    t = " " + text.lower() + " "
    disaster = ["outbreak", "epidemic", "pandemic", "measles", "ebola", "cholera", "coronavirus", "quarantine", "lockdown", "evacuat", "earthquake", "mudslide", "landslide", "flood", "hurricane", "typhoon", "wildfire", "tsunami", "eruption", "famine", "drought", "death toll", "killed", "fatalities", "casualties", "refugee", "displaced", "rescue", "deadly"]
    auth = ["authorities", "officials", "ministry", "province", "mayor", "world health", "health officials", "government said", "police said", "state media", "united nations", "red cross"]
    d = 0
    for w in disaster:
        if w in t:
            d += 1
    if re.search(r"\b(dead|died|deaths|missing)\b", t):
        d += 1
    a = 0
    for w in auth:
        if w in t:
            a += 1
    if d >= 2:
        return 0
    if d >= 1 and a >= 1:
        return 0
    return -1

def lf_business_career_advice_lex(text):
    import re
    t = " " + text.lower() + " "
    career = ["career", "interview", "resume", "cover letter", "boss", "manager", "managers", "colleagues", "coworker", "workplace", "productivity", "promotion", "salary", "mentor", "networking", "burnout", "work-life", "freelanc", "job search", "job offer", "hiring", "recruiter", "linkedin", "employee", "employees", "skills", "profession"]
    advice = ["how to", "ways to", "tips", "guide", "steps to", "why you", "secret to", "habits", "you should", "make the most", "stop doing", "start doing", "best way", "success", "motivation", "mindset", "goals", "lesson", "advice"]
    c = 0
    for w in career:
        if w in t:
            c += 1
    a = 0
    for w in advice:
        if w in t:
            a += 1
    n2 = t.count(" you") + t.count("your ")
    if c >= 2 and a >= 1:
        return 2
    if c >= 1 and a >= 2 and n2 >= 1:
        return 2
    if c >= 1 and n2 >= 2 and "?" in t:
        return 2
    return -1

def lf_scitech_discovery_research_lex(text):
    import re
    t = " " + text.lower() + " "
    strong = ["scientists", "scientist", "study finds", "new study", "study suggests", "research shows", "discovery", "discovered", "fossil", "species", "evolution", "dna", "genome", "quantum", "nasa", "telescope", "asteroid", "galaxy", "archaeolog", "prehistoric", "geolog", "neuroscience", "molecule", "protein", "laboratory", "physicist", "biologist", "astronomer", "seismic"]
    weak = ["study", "research", "science", "scientific", "brain", "space", "planet", "universe", "experiment", "theory", "ancient", "animal", "animals", "humans", "cells", "ocean", "moon", "mars", "genetic", "robot", "software", "internet"]
    s = 0
    for w in strong:
        if w in t:
            s += 1
    a = 0
    for w in weak:
        if w in t:
            a += 1
    if s >= 2:
        return 3
    if s >= 1 and a >= 2:
        return 3
    if s >= 1 and a >= 1 and "?" in t:
        return 3
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geopol_lex, lf_scitech_science_tech_lex, lf_business_commerce_lex, lf_business_workforce_lex, lf_world_protest_rights, lf_business_opinion_long_lex, lf_scitech_platform_culture_lex, lf_world_casualty_auth_pattern, lf_business_consumer_prices_lex, lf_sports_result_roster_lex, lf_world_outbreak_disaster_lex, lf_business_career_advice_lex, lf_scitech_discovery_research_lex]
