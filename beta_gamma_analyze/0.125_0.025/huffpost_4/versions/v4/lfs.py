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
    """职业联赛和大型赛事。"""
    import re

    if re.search(r"\b(?:nfl|nba|mlb|nhl|olympics?|world cup|super bowl|"
                 r"world series|grand slam|playoffs)\b", text.lower()):
        return 1
    return ABSTAIN


def lf_sports_play(text):
    """运动项目、场上角色和得分方式。"""
    import re

    t = text.lower()
    if not re.search(r"\b(?:football|soccer|baseball|basketball|tennis|hockey|"
                 r"quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:econom\w*|business|market\w*|investment|revenue|servers?|"
                 r"data|grid|advertis\w*|holiday\w*|christmas|energy)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:space|nasa|astronauts?|satellites?|planets?|robots?)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:elections?|president\w*|prime minister|government|"
                 r"parliament|diplomat\w*|sanctions)\b", t):
        return ABSTAIN
    return 1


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




def lf_business_work_lex(text):
    import re
    t = text.lower()
    t = t.replace("steve jobs", "steve")
    high = [r"\bwall st(reet)?\b", r"\bmarketing\b", r"\bcorporate\b", r"\bemployees?\b", r"\blayoffs?\b", r"\bshareholders?\b", r"\bsmall business\b", r"\bwomen in business\b", r"\bentrepreneur", r"\bstart-?up", r"\brevenue", r"\bprofits?\b", r"\bfinancial\b", r"\beconomy\b", r"\bjobs?\b", r"\bworkers?\b", r"\bcustomers?\b", r"\binvestors?\b", r"\bmerger", r"\bacquisition", r"\bipo\b", r"\bretail\b", r"\bmanufacturing\b", r"\bwages?\b", r"\bsalar(y|ies)\b", r"\btax(es|ation)?\b"]
    mid = [r"\bbusiness\b", r"\bcompan(y|ies)\b", r"\bfirm", r"\bindustry\b", r"\bsales\b", r"\bhiring\b", r"\bmanagement\b", r"\bmarket\b", r"\bbrand", r"\bclient", r"\bcontract", r"\bbudget\b", r"\bdebt\b", r"\bloan", r"\bbank", r"\btrade\b", r"\bexport", r"\bimport", r"\bbillion\b", r"\bmillion\b", r"\bstocks?\b", r"\bshares\b"]
    neg = [r"\bgame\b", r"\bteam\b", r"\bplayer", r"\bcoach\b", r"\btouchdown", r"\bnba\b", r"\bnfl\b", r"\bplayoff", r"\bmovie\b", r"\balbum\b", r"\bcelebrity\b", r"\bnasa\b", r"\bdisease\b", r"\bvirus\b"]
    h = 0
    for p in high:
        if re.search(p, t):
            h += 1
    m = 0
    for p in mid:
        if re.search(p, t):
            m += 1
    n = 0
    for p in neg:
        if re.search(p, t):
            n += 1
    score = h * 2 + m - n * 2
    if h >= 1 and score >= 2:
        return 2
    if score >= 4:
        return 2
    return -1

def lf_world_crisis_rights_lex(text):
    import re
    t = text.lower()
    strong = [r"\bmyanmar\b", r"\brohingya\b", r"\brefugees?\b", r"\bhuman rights\b", r"\bunited nations\b", r"\bnato\b", r"\bsecurity council\b", r"\bprotesters?\b", r"\bauthorities\b", r"\bofficials?\b", r"\bprime minister\b", r"\bparliament\b", r"\bdiplomat", r"\bambassador", r"\bmilitants?\b", r"\binsurgents?\b", r"\bceasefire\b", r"\bmartial law\b", r"\bdeath toll\b", r"\bmassacre\b", r"\bgenocide\b", r"\basylum\b"]
    mid = [r"\bprotest", r"\bkilled\b", r"\bborder", r"\bgovernment\b", r"\bpresident\b", r"\belection", r"\bcrisis\b", r"\battacks?\b", r"\bbombing\b", r"\brights\b", r"\bleader\b", r"\bminister\b", r"\btroops\b", r"\bmilitary\b", r"\bweapons?\b", r"\bwar\b", r"\bpolice\b", r"\barrested\b", r"\bcourt\b", r"\blaw\b", r"\bpakistan", r"\bafghanistan", r"\bsyria", r"\biraq\b", r"\biran\b", r"\bvenezuela", r"\bisrael\b", r"\bgaza\b", r"\byemen\b", r"\bnigeria\b"]
    neg = [r"\bgame\b", r"\bteam\b", r"\bplayer", r"\bcoach\b", r"\bseason\b", r"\btouchdown", r"\bnba\b", r"\bnfl\b", r"\bstock\b", r"\bcompany\b", r"\bearnings\b", r"\bstartup\b", r"\bproduct\b", r"\bgadget"]
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 2
    for p in mid:
        if re.search(p, t):
            s += 1
    for p in neg:
        if re.search(p, t):
            s -= 2
    tail = t[int(len(t) * 0.4):]
    for p in strong:
        if re.search(p, tail):
            s += 1
    return 0 if s >= 3 else -1

def lf_tech_science_mixed_lex(text):
    import re
    t = text.lower()
    sci = [r"\bspace\b", r"\bnasa\b", r"\bgalaxy\b", r"\bplanet", r"\buniverse\b", r"\btelescope", r"\bsatellite", r"\bastronom", r"\barchaeolog", r"\bfossil", r"\bancient\b", r"\bspecies\b", r"\bevolution", r"\bdna\b", r"\bgenes?\b", r"\bbrain\b", r"\bneuroscience\b", r"\bquantum\b", r"\bphysics\b", r"\bchemistry\b", r"\bbiology\b", r"\bvaccine", r"\bvirus", r"\bdisease", r"\bstud(y|ies)\b", r"\bsuggests\b", r"\bscientists?\b", r"\bmuseum", r"\bclimate\b", r"\bearth\b"]
    tech = [r"\bapple\b", r"\bgoogle\b", r"\bfacebook\b", r"\btwitter\b", r"\bmicrosoft\b", r"\bsmartphone", r"\bcomputer", r"\blaptop", r"\bgadget", r"\bdevice", r"\brobot", r"\bartificial intelligence\b", r"\bcyber", r"\balgorithm", r"\bsoftware\b", r"\binternet\b", r"\bdigital\b", r"\bvirtual reality\b", r"\bdata breach\b", r"\bhacker", r"\btech\b", r"\btechnology\b", r"\bsilicon valley\b"]
    neg = [r"\bgame\b", r"\bteam\b", r"\bplayer", r"\bcoach\b", r"\bnba\b", r"\bnfl\b", r"\btouchdown", r"\belection", r"\bpresident\b", r"\bprotest", r"\bkilled\b", r"\bstock\b", r"\bearnings\b", r"\bmovie\b", r"\bcelebrity\b"]
    s = 0
    for p in sci:
        if re.search(p, t):
            s += 1
    for p in tech:
        if re.search(p, t):
            s += 1
    for p in neg:
        if re.search(p, t):
            s -= 1
    if s <= 0:
        return -1
    if re.search(r"\b(nasa|galaxy|dna|quantum|archaeolog\w*|fossil\w*|telescope\w*|neuroscience|artificial intelligence|cyber\w*|robot\w*|satellite\w*)\b", t):
        return 3
    if s >= 2:
        return 3
    return -1

def lf_world_korea_peninsula_geo(text):
    import re
    t = text.lower()
    pats = [r"north korea", r"kim jong", r"korean peninsula", r"missile", r"warhead", r"nuclear (test|weapon|program|deal|talks|threat|armed)", r"ceasefire", r"airstrike", r"air strike", r"pentagon", r"security council", r"militants", r"\btroops\b", r"\bcoup\b"]
    for p in pats:
        if re.search(p, t):
            return 0
    return -1



def lf_world_geo_incident_lex(text):
    import re
    t = text.lower()
    geo = ["france", "french", "brazil", "israel", "israeli", "palestinian", "russia", "russian", "ukraine", "india", "indian", "pakistan", "china", "chinese", "japan", "japanese", "germany", "german", "britain", "british", "syria", "syrian", "iraq", "iran", "turkey", "mexico", "africa", "african", "europe", "european", "nato", "kremlin", "vatican", "pope", "paris", "london", "mosque", "refugees", "united nations", "prime minister", "foreign minister", "embassy", "saudi", "egypt", "yemen", "afghanistan", "myanmar", "venezuela", "philippines", "indonesia", "nigeria", "kenya", "greece", "italy", "spain", "poland"]
    incident = ["killed", "murder", "murdered", "shooting", "gunman", "attacked", "attack", "bombing", "explosion", "military", "soldiers", "troops", "refugee", "protest", "protesters", "election", "parliament", "arrested", "sentenced", "ceasefire", "sanctions", "migrants", "asylum", "crisis", "flames", "earthquake", "flood", "police said", "officials said", "holocaust", "extremist", "militants"]
    g = 0
    for w in geo:
        if re.search(r"\b" + w, t):
            g += 1
    i = 0
    for w in incident:
        if re.search(r"\b" + w, t):
            i += 1
    if g >= 1 and i >= 1:
        return 0
    if g >= 2:
        return 0
    return -1

def lf_sci_digital_platform_lex(text):
    import re
    t = text.lower()
    strong = ["privacy", "algorithm", "software", "app", "apps", "encryption", "cyber", "digital", "tech", "technology", "hacker", "hackers", "malware", "internet", "online", "website", "web", "smartphone", "browser", "streaming", "social media", "net neutrality", "data", "users", "platform", "silicon", "bandwidth", "server", "database"]
    weak = ["facebook", "google", "twitter", "instagram", "youtube", "snapchat", "linkedin", "reddit", "netflix", "microsoft", "apple", "amazon", "tumblr", "whatsapp"]
    sh = 0
    for w in strong:
        if re.search(r"\b" + w, t):
            sh += 1
    wh = 0
    for w in weak:
        if re.search(r"\b" + w, t):
            wh += 1
    if sh >= 2 or (sh >= 1 and wh >= 1):
        return 3
    return -1

def lf_business_market_consumer_lex(text):
    import re
    t = text.lower()
    terms = ["company", "companies", "business", "businesses", "startup", "startups", "entrepreneur", "entrepreneurs", "brand", "brands", "customers", "consumers", "investors", "investment", "funding", "revenue", "profit", "profits", "sales", "industry", "corporate", "firm", "hiring", "employees", "workplace", "networking", "clients", "merger", "acquisition", "layoffs", "prices", "economy", "economic", "bank", "banks", "finance", "financial", "retail", "tariff", "tariffs", "stock", "shares", "wages", "salary", "career", "resume", "productivity", "management", "manager"]
    hits = 0
    for w in terms:
        if re.search(r"\b" + w, t):
            hits += 1
    if hits >= 2:
        return 2
    return -1

def lf_sci_health_brain_lex(text):
    import re
    t = text.lower()
    terms = ["study", "studies", "scientists", "scientific", "science", "brain", "gene", "genes", "dna", "evolution", "species", "cells", "protein", "virus", "bacteria", "cancer", "medicine", "medical", "healthy", "health", "diet", "sleep", "depression", "obesity", "immune", "drug", "therapy", "psychology", "neuroscience", "fossil", "dinosaur", "archaeolog", "universe", "galaxy", "planet", "mars", "nasa", "telescope", "asteroid", "quantum", "physics", "chemistry", "climate", "ocean", "hormone", "calorie", "cholesterol", "vitamin"]
    sports = ["game", "team", "coach", "touchdown", "quarterback", "playoff"]
    hits = 0
    for w in terms:
        if re.search(r"\b" + w, t):
            hits += 1
    sp = 0
    for w in sports:
        if re.search(r"\b" + w, t):
            sp += 1
    if hits >= 2 and sp < 2:
        return 3
    return -1

def lf_sci_study_report_pattern(text):
    import re
    t = text.lower()
    pats = [r"new study", r"study (finds|found|suggests|shows|showed|reveals|links)", r"according to (a |the )?(new )?study", r"published in (the )?journal", r"scientists (say|have|found|discovered)", r"the science of", r"could pave the way", r"a new (species|fossil|study|discovery)", r"science (says|explains|shows)", r"brain (may|can|could|is)"]
    for p in pats:
        if re.search(p, t):
            return 3
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_work_lex, lf_world_crisis_rights_lex, lf_tech_science_mixed_lex, lf_world_korea_peninsula_geo, lf_world_geo_incident_lex, lf_sci_digital_platform_lex, lf_business_market_consumer_lex, lf_sci_health_brain_lex, lf_sci_study_report_pattern]
