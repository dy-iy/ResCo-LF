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




def lf_business_workplace_lex(text):
    import re
    t = text.lower()
    strong = set(re.findall(r"\b(business|company|companies|corporate|marketing|jobs|workers|employees|customers|economy|financial|tax|taxes|wall st|revenue|profit|profits|startup|entrepreneur|founder|co-founder|investment|investors|shares|stocks|bank|banks|retail|sales|merger|acquisition|bankruptcy|layoffs|hiring|wages|salary|trade|tariffs|manufacturing|industry|firm|firms|client|clients|consumer|consumers|small business|sole-owner|managing director)\b", t))
    if len(strong) >= 2:
        return 2
    if re.search(r"\b(women in business|wall st|small business|startup|entrepreneur|founder|co-founder|sole-owner|layoffs|bankruptcy|marketing|corporate|financial|economy|jobs|workers|employees)\b", t) and re.search(r"\b(company|business|firm|ltd|inc|llc|market|money|pay|work|hired|fired|customers|clients|sales|revenue|profit|tax|investors|shares|banks)\b", t):
        return 2
    return -1

def lf_world_crisis_authorities(text):
    import re
    t = text.lower()
    geos = set(re.findall(r"\b(north korea|south korea|korea|japan|china|chinese|russia|russian|ukraine|syria|iran|iraq|afghanistan|pakistan|india|israel|palestinian|gaza|turkey|saudi|myanmar|bangladesh|venezuela|mexico|britain|british|europe|european union|united nations|nato|parliament|prime minister|foreign minister|government|president|leader|regime|ireland|northern ireland|uk|united kingdom|france|germany|italy|spain|egypt|nigeria|kenya|somalia|libya|yemen|lebanon|jordan|qatar|brazil|canada|australia)\b", t))
    actions = set(re.findall(r"\b(military|nuclear|missile|missiles|troops|protesters|protests|authorities|officials|killed|arrested|attack|bombing|sanctions|diplomat|diplomacy|border|refugee|refugees|ceasefire|rebels|coup|election|rights|amid|crisis|state-run|summit|terrorism|terrorist|militants|insurgents|police)\b", t))
    if len(geos) >= 1 and len(actions) >= 2:
        return 0
    if len(geos) >= 2 and len(actions) >= 1:
        return 0
    return -1

def lf_science_biology_ancient(text):
    import re
    t = text.lower()
    terms = set(re.findall(r"\b(study|studies|science|scientific|scientists|brain|ancient|species|bones|bone|fossil|fossils|evolution|dna|genome|archaeologists|archaeology|museum|humans|human|discovery|discovered|remains|skeleton|skull|neanderthal|pain|medicine|medical|surgery|patients|disease|cells|bacteria|virus|climate|planet|earth|space|nasa|telescope|universe|physics|chemistry|experiment|experiments|suggests|findings|genetic|genes|biology|biological|organs|tissue|infection)\b", t))
    if len(terms) >= 2:
        return 3
    if terms & set(["study","science","brain","museum","fossil","fossils","skeleton","skull","neanderthal","archaeology","space","nasa","planet","earth","dna","genome","virus","bacteria","climate","telescope","universe","surgery","medicine","discovered"]):
        return 3
    return -1

def lf_world_korea_security(text):
    import re
    t = text.lower()
    if not re.search(r"\b(north korea|south korea|kim jong|pyongyang|seoul)\b", t):
        return -1
    if re.search(r"\b(missile|missiles|nuclear|summit|sanctions|launch|launches|weapon|weapons|warhead|icbm|test|tests|trump|kim)\b", t):
        return 0
    return -1

def lf_business_banking_regulation(text):
    import re
    t = text.lower()
    terms = set(re.findall(r"\b(banks|banking|bankers|lobbyists|lobbying|regulators|regulation|regulations|regulatory|legislation|mortgage|mortgages|loans|lending|debt|credit|borrowers|foreclosure|bailout|financial|wall st|stocks|bonds|securities|investment|investors|profit|profits|revenue|earnings|quarter|shareholders|dividends|merger|acquisition|tax|taxes|budget|deficit|trade|tariffs|economy|economic|inflation|unemployment|jobs|workers|wages|salaries|pension|pensions|insurance|real estate|housing market)\b", t))
    if len(terms) >= 2:
        return 2
    if len(terms) == 1 and re.search(r"\b(congress|senate|bill|law|rule|policy|market|money|bank|banks|company|companies|business|government|federal|reserve|fed|financial|tax)\b", t):
        return 2
    return -1



def lf_world_foreign_politics(text):
    import re
    t = text.lower()
    foreign = re.search(r'\b(syria|syrian|korea|korean|russia|russian|india|indian|london|britain|british|france|french|germany|german|china|chinese|japan|japanese|philippines?|philippine|pakistan|afghanistan|iraq|iran|israel|turkey|ukraine|venezuela|mexico|canada|australia|europe|european|nigeria|kenya|egypt|saudi|yemen|qatar|sweden|swedish)\b', t)
    politics = re.search(r'\b(government|president|prime minister|minister|election|parliament|protest\w*|refugee\w*|army|military|troops|court|leader\w*|officials?|authorities|rights|border|sanctions|embassy|treaty|diplomat\w*|extradition|prosecutors?)\b', t)
    if foreign and politics:
        return 0
    return -1

def lf_tech_social_cyber_lex(text):
    import re
    t = text.lower()
    strong = [r'\bfacebook\b', r'\bgoogle\b', r'\binstagram\b', r'\btwitter\b', r'\byoutube\b', r'\bsocial media\b', r'\bprivacy\b', r'\bhackers?\b', r'\bcyber\w*\b', r'\bmalware\b', r'\bapps?\b', r'\bsoftware\b', r'\balgorithm\w*\b', r'\bwebsite\b', r'\bvirtual reality\b', r'\brobot\w*\b', r'\bwearable\b', r'\bsmartphone\b', r'\bandroid\b', r'\bfbi\b', r'\bdata breach\b', r'\bsecurity breach\b', r'\bapple\b']
    weak = [r'\bonline\b', r'\binternet\b', r'\bdigital\b', r'\busers?\b', r'\bpersonal data\b', r'\bdata\b', r'\bhumans\b', r'\banimal\w*\b', r'\btech(nology)?\b']
    s = 0
    for p in strong:
        if re.search(p, t):
            s += 1
    w = 0
    for p in weak:
        if re.search(p, t):
            w += 1
    if s >= 2 or (s >= 1 and w >= 1):
        return 3
    return -1

def lf_business_career_economy_lex(text):
    import re
    t = text.lower()
    biz = [r'\bbusiness\b', r'\bcompanies\b', r'\bcompany\b', r'\bcorporate\b', r'\bcorporations?\b', r'\bjobs?\b', r'\bcareer\b', r'\bworkers?\b', r'\bemployees?\b', r'\bcustomers?\b', r'\bmarketing\b', r'\bindustry\b', r'\beconom(y|ic)\b', r'\bsuccess\b', r'\bimportant\b', r'\bstores?\b', r'\bbrand\b', r'\bsales\b', r'\bprofit\b', r'\bstartup\b', r'\bentrepreneur\w*\b', r'\bmanager\w*\b', r'\bboss\b', r'\bsalar\w*\b', r'\bhiring\b', r'\bworkplace\b', r'\boffice\b', r'\bconsumers?\b', r'\bmarkets?\b', r'\binvestment\b', r'\btrade\b', r'\bretail\b', r'\bmanufacturing\b', r'\bincome\b', r'\bwealth\b', r'\bcapitalis\w*\b', r'\bwork\b', r'\bpay\b', r'\bwages?\b']
    tech = [r'\bfacebook\b', r'\bgoogle\b', r'\bapple\b', r'\binstagram\b', r'\bhackers?\b', r'\bcyber\w*\b', r'\bprivacy\b', r'\bapps?\b', r'\bsoftware\b', r'\binternet\b', r'\bonline\b', r'\bdata\b']
    hits = 0
    for p in biz:
        if re.search(p, t):
            hits += 1
    tech_hits = 0
    for p in tech:
        if re.search(p, t):
            tech_hits += 1
    if tech_hits >= 1:
        if hits >= 3:
            return 2
        return -1
    if hits >= 2:
        return 2
    return -1

def lf_world_global_signal_lex(text):
    import re
    t = text.lower()
    signal = [r'\bkilled\b', r'\bauthorities\b', r'\brights\b', r'\bleader\w*\b', r'\bofficials?\b', r'\bmurder\w*\b', r'\bamid\b', r'\bprosecutor\w*\b', r'\bextradition\b', r'\bgovernment\b', r'\bpresident\b', r'\bministers?\b', r'\barmy\b', r'\bmilitary\b', r'\btroops\b', r'\bsoldiers?\b', r'\brefugee\w*\b', r'\bprotest\w*\b', r'\belection\w*\b', r'\bcourt\b', r'\bcharged\b', r'\barrest\w*\b', r'\bmissing\b', r'\bwounded\b', r'\bceasefire\b', r'\bsanctions\b', r'\bfatalit\w*\b', r'\bdefect\w*\b']
    countries = [r'\bsyria\b', r'\bkorea\b', r'\brussia\b', r'\bindia\b', r'\blondon\b', r'\bsweden\b', r'\bphilippine\w*\b', r'\bchina\b', r'\bjapan\b', r'\bfrance\b', r'\bgermany\b', r'\bbritain\b', r'\bmexico\b', r'\bcanada\b', r'\baustralia\b', r'\beurope\b', r'\bisrael\b', r'\biran\b', r'\biraq\b', r'\bturkey\b', r'\bukraine\b', r'\bvenezuela\b']
    hits = 0
    for p in signal:
        if re.search(p, t):
            hits += 1
    c_hits = 0
    for p in countries:
        if re.search(p, t):
            c_hits += 1
    if hits >= 3:
        return 0
    if c_hits >= 1 and hits >= 2:
        return 0
    return -1

def lf_world_casualty_authority(text):
    import re
    t = text.lower()
    casualty = re.search(r'\b(killed|dead|died|deaths?|missing|injured|wounded|capsiz\w*|casualt\w*|fatalit\w*|murder\w*|shooting|bombing|explosion|attack)\b', t)
    authority = re.search(r'\b(officials?|authorities|police|government|military|troops|army|ministers?|president|prime minister|court|prosecutors?|spokesman|spokeswoman)\b', t)
    if casualty and authority:
        return 0
    return -1



def lf_tech_digital_platform_animal_lex(text):
    import re
    t = text.lower()
    digital = ["facebook", "apple", "google", "microsoft", "twitter", "snapchat", "instagram", "app", "apps", "online", "internet", "website", "software", "smartphone", "iphone", "android", "cyber", "hack", "hacked", "privacy", "algorithm", "robot", "artificial intelligence", "tech", "technology", "digital", "platform", "device", "gadget"]
    animal = ["monkey", "animal", "animals", "species", "wildlife", "creature", "zoo", "dinosaur", "fossil"]
    strong_digital = ["facebook", "google", "cyber", "hack", "hacked", "smartphone", "iphone", "android", "software", "algorithm", "robot", "artificial intelligence"]
    strong_animal = ["monkey", "species", "wildlife", "dinosaur", "fossil"]
    for w in strong_digital:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            return 3
    for w in strong_animal:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            return 3
    dh = 0
    for w in digital:
        dh += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    ah = 0
    for w in animal:
        ah += len(re.findall(r'\b' + re.escape(w) + r'\b', t))
    if dh >= 2 or ah >= 2:
        return 3
    return -1

def lf_sports_game_fan_context(text):
    import re
    t = text.lower()
    terms = ["game", "games", "fans", "fan", "team", "teams", "player", "players", "coach", "coaches", "win", "wins", "won", "season", "championship", "athletes", "athlete", "score", "scored", "playoffs", "stadium", "roster", "match", "tournament", "league", "referee", "touchdown", "home run", "pitching", "inning", "preseason"]
    hits = 0
    for w in terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    context = ["game", "games", "fans", "fan", "team", "teams", "player", "players", "coach", "coaches", "season", "championship", "athletes", "athlete", "playoffs", "stadium", "roster", "match", "tournament", "league", "referee", "touchdown", "home run", "pitching", "inning", "preseason"]
    ctx_hit = False
    for w in context:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            ctx_hit = True
    if hits >= 2 and ctx_hit:
        return 1
    return -1

def lf_world_disaster_casualty_lex(text):
    import re
    t = text.lower()
    terms = ["killed", "death toll", "dead", "died", "survivors", "wounded", "injured", "casualties", "rescue", "disaster", "earthquake", "flood", "wildfire", "hurricane", "typhoon", "explosion", "bombing", "shooting", "mosque", "cathedral", "refugees", "famine", "drought"]
    hits = 0
    for w in terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    if hits >= 2:
        return 0
    return -1

def lf_business_management_consumer_lex(text):
    import re
    t = text.lower()
    terms = ["company", "companies", "business", "businesses", "management", "manager", "union", "workers", "employees", "jobs", "stores", "retail", "marketing", "advertising", "industry", "corporate", "corporation", "consumer", "consumers", "customers", "money", "tax", "taxes", "law", "laws", "regulation", "profit", "profits", "sales", "revenue", "market", "markets", "economy", "economic", "uber", "taxi", "taxis", "startup", "entrepreneur", "wages", "salary", "hiring", "layoffs"]
    hits = 0
    for w in terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    context = ["management", "union", "workers", "employees", "jobs", "stores", "retail", "marketing", "industry", "consumer", "consumers", "customers", "tax", "taxes", "law", "laws", "regulation", "uber", "taxi", "taxis", "wages", "salary", "hiring", "layoffs", "corporate"]
    ctx_hit = False
    for w in context:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            ctx_hit = True
    if hits >= 2 and ctx_hit:
        return 2
    return -1

def lf_world_leader_reputation_lex(text):
    import re
    t = text.lower()
    terms = ["president", "prime minister", "minister", "leader", "government", "countries", "nations", "global", "foreign", "diplomatic", "diplomacy", "embassy", "summit", "sanctions", "treaty", "united nations", "parliament", "reputation", "international", "coalition", "ambassador", "state department"]
    hits = 0
    for w in terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            hits += 1
    context = ["global", "countries", "nations", "foreign", "international", "leader", "reputation", "summit", "embassy", "diplomatic", "ambassador", "united nations", "parliament"]
    ctx_hit = False
    for w in context:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            ctx_hit = True
    if hits >= 2 and ctx_hit:
        return 0
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_workplace_lex, lf_world_crisis_authorities, lf_science_biology_ancient, lf_world_korea_security, lf_business_banking_regulation, lf_world_foreign_politics, lf_tech_social_cyber_lex, lf_business_career_economy_lex, lf_world_global_signal_lex, lf_world_casualty_authority, lf_tech_digital_platform_animal_lex, lf_sports_game_fan_context, lf_world_disaster_casualty_lex, lf_business_management_consumer_lex, lf_world_leader_reputation_lex]
