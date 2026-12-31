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




def lf_business_enterprise_work(text):
    import re
    t = text.lower()
    if re.search(r'\bsteve jobs\b', t):
        return ABSTAIN
    strong = set(re.findall(r'\b(?:business|businesses|compan(?:y|ies)|corporate|corporation|startup|start-up|founder|entrepreneur\w*|marketing|brand|customers?|consumers?|employees?|workers?|workforce|jobs?|hiring|workplace|industr(?:y|ies)|retail|sales|revenue|profits?|investors?|executives?|management|manufactur\w*|supply chain|wall street|shareholders?)\b', t))
    weak = set(re.findall(r'\b(?:tax|taxes|wages?|salary|salaries|banks?|economy|economic|financial|finance|markets?|trade|tariffs?|productivity|firms?|venture|capital|investment)\b', t))
    if re.search(r'\b(?:software|app|apps|device|gadget|smartphone|tablet|operating system|algorithm|robot)\b', t) and len(strong) < 3 and not re.search(r'\b(?:business|startup|founder|entrepreneur|marketing|revenue|profits?|sales|employees|workers|retail)\b', t):
        return ABSTAIN
    if len(strong) >= 2 or (len(strong) >= 1 and len(weak) >= 1):
        return 2
    return ABSTAIN

def lf_world_conflict_authority(text):
    import re
    t = text.lower()
    geo = re.search(r'\b(?:north korea|south korea|korea|syria|iran|iraq|afghanistan|pakistan|israel|palestin\w*|myanmar|rohingya|venezuela|yemen|turkey|russia|ukraine|china|japan|nigeria|somalia|libya|lebanon|egypt|india|bangladesh|saudi|qatar)\b', t)
    conflict = re.search(r'\b(?:missiles?|nuclear|airstrikes?|bombing|troops?|military|militants?|insurgents?|protest(?:s|ers?)?|killed|murder\w*|arrested|terroris\w*|refugees?|crisis|sanctions?|human rights|authorities|officials|rebels?|ceasefire|war)\b', t)
    if geo and conflict:
        return 0
    return ABSTAIN

def lf_scitech_science_research(text):
    import re
    t = text.lower()
    hits = set(re.findall(r'\b(?:science|scientific|scientists?|study|studies|research|nasa|telescope|spacecraft|space|mars|moon|orbit|astronaut\w*|brain|species|evolution|genetic|genes?|dna|fossils?|ancient|planets?|quantum|physics|chemistry|biology|viruses?|bacteria|cyber|artificial intelligence|robots?|algorithms?|software|climate|humans|earth)\b', t))
    if len(hits) >= 2:
        return 3
    if re.search(r'\b(?:nasa|telescope|spacecraft|space|quantum|dna|genetic|fossils?|species|evolution|brain|artificial intelligence|scientific|scientists?|science)\b', t):
        return 3
    return ABSTAIN

def lf_world_leader_geopolitics(text):
    import re
    t = text.lower()
    leader = re.search(r'\b(?:president|prime minister|premier|chancellor|foreign minister|king|leader|government|parliament|congress|senate|officials?|authorities)\b', t)
    intl = re.search(r'\b(?:united nations|un\b|summit|talks|treaty|sanctions?|embassy|diplomat\w*|foreign policy|elections?|referendum|military|nuclear|missiles?|war|conflict|border|refugees?|human rights|north korea|korea|syria|iran|russia|china|israel|palestine|myanmar|rohingya|venezuela|yemen|afghanistan|pakistan|ukraine|turkey|troops?)\b', t)
    business = re.search(r'\b(?:tax cuts?|bailout|euro[- ]?zone|budget|deficit|unemployment|economy|economic|markets?|stocks?|financial|banks?|net worth|hiring|jobs|wages?|recession|gdp|inflation|shareholders?|revenue|profits?|tariffs?)\b', t)
    if not (leader and intl):
        return ABSTAIN
    if business and not re.search(r'\b(?:war|conflict|military|troops?|sanctions?|peace talks|diplomat\w*|united nations|embassy|refugees?|nuclear|missiles?|border|human rights)\b', t):
        return ABSTAIN
    return 0

def lf_business_finance_economy(text):
    import re
    t = text.lower()
    fin = set(re.findall(r'\b(?:economy|economic|financial|finance|markets?|stocks?|shares?|investors?|investment|banks?|banking|bailout|budget|deficit|debt|inflation|recession|gdp|tax(?:es)?|tariffs?|trade|wages?|unemployment|jobs?|hiring|wall street|federal reserve|interest rates?|mortgages?|credit|loans?|profits?|revenue|earnings|merger|acquisition)\b', t))
    if len(fin) < 2:
        return ABSTAIN
    if re.search(r'\b(?:steve jobs|apple|iphone|software|device|algorithm)\b', t) and not re.search(r'\b(?:economy|financial|market|stocks?|bank|investors?|revenue|profits?|earnings|bailout|budget|tax|tariffs?|wall street)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:nfl|nba|mlb|nhl|team|player|coach|quarterback|touchdown|playoffs?|championship)\b', t) and not re.search(r'\b(?:economy|financial|markets?|stocks?|banks?|bailout|budget|deficit|inflation|recession|gdp|tax|tariffs?|wall street|federal reserve|interest rates?|mortgage|profits?|revenue|earnings|merger)\b', t):
        return ABSTAIN
    return 2



def lf_sports_teams_athletes(text):
    import re
    t = text.lower()
    strong = r"\b(?:dunk\w*|touchdowns?|home runs?|rebounds?|playoffs?|championship|roster|rookie|quarterbacks?|goalkeepers?|strikers?|pitchers?|all[- ]star|mvp|ncaa|coach|athletes?|golfers?|golf|tennis|boxing|ufc|nascar|marathon|weightlifting)\b"
    team = r"\b(?:team|teams|player|players|fans|season|match|game|games|win|wins|score|scored|league|tournament|sports)\b"
    if re.search(strong, t):
        if re.search(r"\b(?:business|company|stocks?|shares?|earnings|revenue|sales|profit|ceo)\b", t):
            return ABSTAIN
        return 1
    if len(re.findall(team, t)) >= 2:
        return 1
    return ABSTAIN

def lf_world_crisis_authority_general(text):
    import re
    t = text.lower()
    incident = r"\b(?:killed|missing|dead|died|capsiz\w*|executed|execution|earthquake|protesters?|refugees?|sanctions|troops|military|airstrike|attack|murder|hostage|defected|detained|held by|prisoner)\b"
    authority = r"\b(?:officials?|authorities|police|government|minister|president|country|north korea|south korea|japan|philippines|london|india|iran|russia|china|europe|africa|middle east|united states)\b"
    if re.search(incident, t) and re.search(authority, t):
        if re.search(r"\b(?:football|basketball|baseball|hockey|tennis|soccer|touchdown|home run|dunk|coach|player|team|game|championship)\b", t):
            return ABSTAIN
        return 0
    return ABSTAIN

def lf_tech_digital_social(text):
    import re
    t = text.lower()
    platforms = r"\b(?:facebook|google|twitter|instagram|snapchat|youtube|reddit|whatsapp|tiktok|linkedin|apple|microsoft|amazon)\b"
    digital = r"\b(?:social media|apps?|online|internet|website|platform|users?|content|news feed|journalism|privacy|passwords?|account|algorithm|digital|cyber|hackers?|hacking|data breach|software|update)\b"
    if re.search(platforms, t) and re.search(digital, t):
        if re.search(r"\b(?:stocks?|shares?|earnings|revenue|sales|profit|market value|ceo|acquisition|merger)\b", t):
            return ABSTAIN
        return 3
    if re.search(r"\b(?:cyber(?:attack|security)?|hackers?|data breach|privacy settings|social media|online privacy|passwords?|malware|ransomware)\b", t):
        if re.search(r"\b(?:researchers?|experts?|users?|company|platform|security|account|data|internet|online|digital|apps?)\b", t):
            return 3
    return ABSTAIN

def lf_business_workplace_growth(text):
    import re
    t = text.lower()
    core = r"\b(?:business|company|companies|startup|entrepreneur\w*|marketing|customers?|sales|employees?|workplace|profit|revenue|hiring|jobs|career|ceo|stores?|retail)\b"
    context = r"\b(?:success|growth|strategy|build(?:ing)?|work(?:ing)?|life|money|market|team|leaders?|people|time|productivity|management|brand)\b"
    if re.search(core, t) and re.search(context, t):
        if re.search(r"\b(?:president|senate|congress|election|parliament|military|war|police|killed|earthquake|nfl|nba|football|basketball|soccer|game|player|coach)\b", t):
            return ABSTAIN
        return 2
    return ABSTAIN

def lf_world_geopolitics_rights(text):
    import re
    t = text.lower()
    intl = r"\b(?:global|international|foreign|diplomatic|united nations|european union|nato|north korea|russia|china|iran|japan|india|britain|france|germany|middle east|asia|africa|world)\b"
    gov = r"\b(?:president|prime minister|leader|government|regime|election|rights|protesters?|foreign policy|reputation|standing|sanctions|treaty|court|parliament|minister|defected|detained)\b"
    if re.search(intl, t) and re.search(gov, t):
        if re.search(r"\b(?:world cup|championship|tournament|team|player|coach|game|sports?|nba|nfl)\b", t):
            return ABSTAIN
        if re.search(r"\b(?:company|business|corporate|stocks?|shares?|market|sales|revenue|earnings|profit|economy|economic|tax cuts?|budget|ceo)\b", t):
            return ABSTAIN
        return 0
    return ABSTAIN



def lf_scitech_platform_privacy(text):
    import re
    t = text.lower()
    plat = r'\b(?:apple|google|facebook|instagram|twitter|samsung|microsoft|amazon|social media|social network|smartphone|tablet|app|apps|software|browser|website|internet|online|digital|cyber|algorithm|privacy|encryption|platform|device|devices|operating system|data)\b'
    ctx = r'\b(?:tech|technology|digital|online|internet|software|app|apps|device|devices|privacy|encryption|cyber|data|social media|social network|phone|browser|website|platform|algorithm|users?|screen|update|feature|security)\b'
    hard = r'\b(?:software|app|apps|algorithm|privacy|encryption|cybersecurity|cyber|device|devices|browser|operating system|smartphone|tablet|data breach|security|screen time|user data)\b'
    if not (re.search(plat, t) and re.search(ctx, t)):
        return ABSTAIN
    if re.search(r'\b(?:job|jobs|career|hiring|workers?|employees?|employers?|workplace|retail|retailer|sales|revenue|profit|earnings|stocks?|shares?|investor|market|company|companies|business|businesses|startup|founders?|owners?|clients?|customers?)\b', t) and not re.search(hard, t):
        return ABSTAIN
    if re.search(r'\b(?:government|authorities|police|military|troops|territory|border|lockdown|autonomy|election|president|prime minister|minister|parliament|protesters?|killed|refugee|conflict)\b', t) and not re.search(hard, t):
        return ABSTAIN
    if re.search(r'\b(?:game|games|team|players?|coach|match|season|championship|tournament|league|olympic|touchdown|dunk|goal|nba|nfl|nhl|mlb)\b', t) and not re.search(hard, t):
        return ABSTAIN
    return 3

def lf_world_public_affairs(text):
    import re
    t = text.lower()
    geo = r'\b(?:country|countries|nation|nations|international|global|foreign|abroad|france|paris|brazil|china|hong kong|korea|india|israel|russia|ukraine|iran|japan|britain|europe|africa|asia|middle east)\b'
    pub = r'\b(?:president|prime minister|minister|government|authorities|police|officials?|parliament|court|election|protesters?|rights|sanctions|treaty|detained|killed|injured|fire|flames|earthquake|flood|attack|pope|church|cathedral|museum)\b'
    if re.search(geo, t) and re.search(pub, t):
        if re.search(r'\b(?:tariff|tariffs|trade war|retaliate|imports?|exports?|wine|taxes?)\b', t) and not re.search(r'\b(?:earthquake|fire|flames|killed|war|military|refugee|human rights)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:nba|nfl|olympics?|game|team|player|coach|match|season|championship|football|soccer|baseball|basketball|tennis|hockey)\b', t) and not re.search(r'\b(?:president|government|minister|authorities|earthquake|fire|flames|killed)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:company|business|corporate|stocks?|shares?|market|sales|revenue|earnings|profit|economy|economic|tax|budget|ceo|net worth|investment)\b', t) and not re.search(r'\b(?:president|government|minister|authorities|earthquake|fire|flames|killed|parliament|court)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:software|internet|online|digital|privacy|censorship|website|computer|phone|data|algorithm)\b', t) and not re.search(r'\b(?:president|government|minister|authorities|earthquake|fire|flames|killed|parliament|court)\b', t):
            return ABSTAIN
        return 0
    return ABSTAIN

def lf_scitech_research_history(text):
    import re
    t = text.lower()
    sci = r'\b(?:study|studies|research|researchers?|archaeologists?|discovery|discovered|ancient|artifacts?|fossils?|evolution|species|universe|planet|earth|centuries-old|prehistoric|dinosaur|dna|genome|genetic|astronomers?|telescope|excavation)\b|\d[\d,]*\s+years ago'
    evid = r'\b(?:study|studies|found|suggests?|shows?|reveals?|discovered|ancient|years ago|centuries-old|archaeologists?|researchers?|excavation)\b'
    hard_sci = r'\b(?:archaeologists?|artifacts?|fossils?|evolution|species|universe|planet|earth|prehistoric|dinosaur|dna|genome|genetic|astronomers?|telescope|excavation|centuries-old)\b'
    if not (re.search(sci, t) and re.search(evid, t)):
        return ABSTAIN
    if re.search(r'\b(?:company|companies|business|businesses|corporate|workers?|employees?|jobs?|career|sales|revenue|profit|earnings|market|stocks?|shares?|investor|management|manager|executive|clients?|customers?|startup|founders?|economy|economic|tax|budget|industry|innovation|innovative|design science|entrepreneurs?|brand|marketing)\b', t) and not re.search(hard_sci, t):
        return ABSTAIN
    if re.search(r'\b(?:game|games|team|players?|coach|match|season|championship|tournament|league|olympic|touchdown|dunk|goal|premier league|nba|nfl|mlb|nhl|goalkeeper|record)\b', t) and not re.search(hard_sci, t):
        return ABSTAIN
    if re.search(r'\b(?:president|prime minister|government|authorities|police|election|senate|congress|parliament|killed|troops|military|refugee)\b', t) and not re.search(hard_sci, t):
        return ABSTAIN
    return 3

def lf_business_work_career(text):
    import re
    t = text.lower()
    work = r'\b(?:career|workplace|boss|manager|management|employee|employees|coworkers?|interview|resume|productivity|salary|wages|promotion|networking|conference|conferences|leadership|entrepreneur|startup|startups|customer|customers|workers|jobs?|hiring|recruiting|success|attitude|habits?|goals?)\b'
    bus = r'\b(?:business|company|companies|corporate|office|professional|money|income|market|sales|profit|budget|tax|prices?|stores?|economy|financial|investment|clients?|success|attitude|goals?|time)\b'
    if re.search(work, t) and re.search(bus, t):
        if re.search(r'\b(?:sports?|nba|nfl|game|team|player|coach|match|season|championship|football|soccer|baseball|basketball)\b', t) and not re.search(r'\b(?:business|company|corporate|workers|employees|salary|jobs?|career|workplace)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:president|government|minister|election|parliament|court|war|military|refugee|earthquake|fire|flames)\b', t) and not re.search(r'\b(?:business|company|corporate|workers|employees|salary|jobs?|career|workplace)\b', t):
            return ABSTAIN
        return 2
    return ABSTAIN

def lf_sports_athlete_media(text):
    import re
    t = text.lower()
    ath = r'\b(?:lebron|james|warriors|curry|espn|athlete|athletes|quarterback|coach|fan|fans|player|players|team|teams|league|nba|nfl|nhl|sports|sport)\b'
    ctx = r'\b(?:game|games|win|wins|won|season|match|matches|score|scored|goal|touchdown|home run|championship|playoffs?|tournament|training|court|field|stadium|roster|draft|trade|injury|injured)\b'
    strong = r'\b(?:touchdown|home run|goal|score|scored|championship|playoffs?|tournament|roster|draft|season|match|training|stadium|court|field|injury)\b'
    if re.search(ath, t) and re.search(ctx, t):
        if re.search(r'\b(?:president|government|minister|election|parliament|war|military|refugee|earthquake|protesters?|sanctions|treaty)\b', t) and not re.search(strong, t):
            return ABSTAIN
        if re.search(r'\b(?:business|company|corporate|stocks?|market|revenue|profit|earnings|investment|tax|economy|economic)\b', t) and not re.search(strong, t):
            return ABSTAIN
        if re.search(r'\b(?:software|internet|online|digital|privacy|website|computer|phone|data|algorithm)\b', t) and not re.search(strong, t):
            return ABSTAIN
        return 1
    return ABSTAIN



def lf_world_disaster_casualty(text):
    import re
    t = text.lower()
    event = r'\b(?:earthquake|volcano|volcanic|eruption|flood|flooding|hurricane|typhoon|cyclone|storm|landslide|wildfire|tsunami|epidemic|outbreak|virus|coronavirus|pandemic|infections?|quarantine|lockdown|evacuat(?:e|ed|ion|ing)?|rescue|rescuers|displaced|refugees?|flee|fled|casualties|death toll|killed|dead|injured|missing|wounded|collapsed|crash|derailment|explosion)\b'
    auth = r'\b(?:authorities|officials|government|police|rescue|emergency|troops|military|health officials?|ministry|agency|country|region|city|province|state|island|border|coast|residents?|people)\b'
    if re.search(event, t) and re.search(auth, t):
        if re.search(r'\b(?:game|games|team|players?|coach|match|season|championship|tournament|league|olympic|touchdown|dunk|goal|sports?)\b', t) and not re.search(r'\b(?:killed|dead|injured|missing|wounded|evacuat|rescue|authorities|officials|residents?|displaced|refugees?|death toll)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:company|companies|business|corporate|stocks?|shares?|market|revenue|profit|earnings|sales|economy|economic|tax|budget|investor|bank)\b', t) and not re.search(r'\b(?:authorities|officials|killed|dead|injured|evacuat|residents?|rescue|displaced|refugees?)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:app|apps|software|algorithm|device|privacy|encryption|online|internet|website|platform|digital)\b', t) and not re.search(r'\b(?:killed|dead|authorities|officials|evacuat|rescue|residents?|government)\b', t):
            return ABSTAIN
        return 0
    return ABSTAIN

def lf_business_work_economy(text):
    import re
    t = text.lower()
    work = r'\b(?:jobs?|workers?|employees?|employers?|workforce|hiring|layoffs?|unemployment|wages?|salaries|salary|labor|labour|union|workplace|office|career|careers|profession|professional|professionals|colleagues?|boss|manager|managers|executive|executives|entrepreneur|entrepreneurs|founder|founders|startup|startups|company|companies|business|businesses|corporate)\b'
    econ = r'\b(?:economy|economic|economically|tax|taxes|budget|income|benefits|retirement|pension|profit|profits|revenue|sales|market|markets|prices?|costs?|spending|consumers?|customers?|clients?|industry|industries|firms?|hiring|layoffs?|unemployment|wages?|salaries|pay|paid|money|finance|financial|investment|investments)\b'
    if re.search(work, t) and re.search(econ, t):
        if re.search(r'\b(?:touchdown|dunk|home run|playoff|playoffs|world series|super bowl|nba|nfl|mlb|nhl|goal|goals|scored|quarterback|pitcher|batter|roster|injured reserve)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:killed|troops|militants|airstrike|missile|refugees|ceasefire|earthquake|flood|hurricane|evacuat)\b', t) and not re.search(r'\b(?:company|business|corporate|workers?|jobs?|economy|economic|market|tax|budget|wages?)\b', t):
            return ABSTAIN
        return 2
    return ABSTAIN

def lf_business_consumer_market(text):
    import re
    t = text.lower()
    biz = r'\b(?:company|companies|corporation|corporate|business|businesses|brand|brands|retailer|retail|chain|franchise|firm|firms|industry|manufacturer|seller|vendor|merchant|store|stores|restaurant|hotel|airline|bank|insurer|investor|shareholder)\b'
    commerce = r'\b(?:consumer|consumers|customer|customers|shopper|shoppers|buyer|buyers|sales|sell|selling|sold|purchase|purchases|pricing|price|prices|discount|marketing|advertis(?:e|ing|ement)|campaign|product|products|merchandise|lawsuit|settlement|refund|recall|subscription|checkout|supply|supplier|inventory|delivery|shipping)\b'
    if re.search(biz, t) and re.search(commerce, t):
        if re.search(r'\b(?:game|games|team|teams|player|players|coach|match|season|championship|tournament|league|olympic|touchdown|dunk|goal)\b', t) and not re.search(r'\b(?:stock|stocks|share|shares|revenue|profit|earnings|market|sales|company|corporate|business)\b', t):
            return ABSTAIN
        if re.search(r'\b(?:study|studies|researchers?|scientists?|discovered|ancient|species|planet|universe|telescope|algorithm|software|app|apps|device|devices|privacy|encryption)\b', t) and not re.search(r'\b(?:company|business|corporate|sales|revenue|profit|earnings|market|stock|shares|retail|customer|consumer)\b', t):
            return ABSTAIN
        return 2
    return ABSTAIN

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_enterprise_work, lf_world_conflict_authority, lf_scitech_science_research, lf_world_leader_geopolitics, lf_business_finance_economy, lf_sports_teams_athletes, lf_world_crisis_authority_general, lf_tech_digital_social, lf_business_workplace_growth, lf_world_geopolitics_rights, lf_scitech_platform_privacy, lf_world_public_affairs, lf_scitech_research_history, lf_business_work_career, lf_sports_athlete_media, lf_world_disaster_casualty, lf_business_work_economy, lf_business_consumer_market]
