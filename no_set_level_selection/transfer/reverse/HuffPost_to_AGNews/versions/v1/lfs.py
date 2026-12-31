"""HuffPost 四分类初始规则。国际、体育、商业、科技分别为 0、1、2、3。"""

ABSTAIN = -1


def lf_world_diplomacy(text):
    import re
    t = text.lower()
    diplo = re.search(r'\b(?:prime minister|foreign minister|parliament|presidential election|united nations|ambassadors?|diplomats?|peace talks)\b', t)
    if not diplo:
        return ABSTAIN
    strict_world = re.search(r'\b(?:united nations|peace talks|foreign minister|diplomat|sanctions|treaty|alliance|war|conflict|foreign policy|security council)\b', t)
    econ = re.search(r'\b(?:tax cuts?|tax|bailout|budget|euro|eurozone|economy|economic|finance|financial|market|debt|bank|hiring|net worth|investment|trade|currency|recession|inflation|unemployment|summit(?:s)?)\b', t)
    sports = re.search(r'\b(?:olympics?|world cup|super bowl|nfl|nba|mlb|nhl|football|soccer|baseball|basketball|quarterback|athlete|athletes|team|teams|sports?)\b', t)
    if econ and not strict_world:
        return ABSTAIN
    if sports and not strict_world:
        return ABSTAIN
    return 0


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
    import re
    t = text.lower()
    sport = re.search(r'\b(?:football|soccer|baseball|basketball|tennis|hockey|quarterbacks?|goalkeepers?|touchdowns?|home runs?)\b', t)
    if not sport:
        return ABSTAIN
    strong_play = re.search(r'\b(?:team|teams|player|players|coach|score|scored|season|league|tournament|championship|goal|touchdown|home run|quarterback|goalkeeper|match|playoff)\b', t)
    competition = re.search(r'\b(?:game|games|match|score|scored|coach|season|league|tournament|championship|playoff|playoffs)\b', t)
    business = re.search(r'\b(?:business|company|companies|entrepreneur|investment|investor|market|markets|economic|economy|finance|financial|tax|trade|summit(?:s)?|conference|ceo|server|servers|data|energy|grid)\b', t)
    political = re.search(r'\b(?:president|government|protest(?:s|ers?)?|parliament|congress|senate|election|regime|minister|policy|politics)\b', t)
    tech_sci = re.search(r'\b(?:space|nasa|astronaut|zero gravity|planet|mars|technology|tech|device|app|software|internet|scientist|science|research|study|injury|injuries|concussion|health)\b', t)
    if business and not strong_play:
        return ABSTAIN
    if political and not strong_play:
        return ABSTAIN
    if tech_sci and not competition:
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




def lf_world_geo_lexicon(text):
    import re
    t = text.lower()
    terms = ["north korea", "south korea", "pyongyang", "seoul", "nuclear", "missile", "military", "troops", "ceasefire", "sanctions", "refugee", "rohingya", "protesters", "human rights", "authorities", "officials", "killed", "attack", "bombing", "terror", "militant", "insurgent", "border", "united nations", "diplomat", "foreign minister", "prime minister", "kremlin", "israel", "palestine", "gaza", "syria", "iran", "iraq", "afghanistan", "pakistan", "ukraine", "russia", "china"]
    hits = 0
    for w in terms:
        if w in t:
            hits += 1
    if hits >= 2:
        return 0
    if hits == 1 and re.search(r'\\b(killed|attack|nuclear|missile|protesters|refugee|rohingya|military)\\b', t):
        return 0
    return -1



def lf_scitech_internet_platforms(text):
    import re
    t = text.lower()
    strong = [r"\bfacebook\b", r"\bgoogle\b", r"\btwitter\b", r"\byoutube\b", r"\binstagram\b", r"\bsnapchat\b", r"\bnetflix\b", r"\bsocial media\b", r"\bartificial intelligence\b", r"\bvirtual reality\b", r"\balgorithm(s)?\b", r"\bcyber\b", r"\bsoftware\b", r"\bsmartphone(s)?\b", r"\bwebsite(s)?\b", r"\bapp\b", r"\bapps\b", r"\bstreaming\b", r"\brobots?\b", r"\bdrone(s)?\b", r"\bhack(ers|ing)?\b", r"\bpassword(s)?\b", r"\bmobile (payments?|apps?)\b", r"\btech (scene|industry|companies|company|startup|firm)\b"]
    weak = [r"\binternet\b", r"\bonline\b", r"\bdigital\b", r"\bdata\b", r"\bplatform(s)?\b", r"\btech\b", r"\btechnology\b", r"\bapple\b", r"\bamazon\b", r"\bmicrosoft\b", r"\bdevice(s)?\b", r"\bgadget(s)?\b", r"\bcomputers?\b", r"\bnetwork\b"]
    hs = 0
    for p in strong:
        hs += len(re.findall(p, t))
    hw = 0
    for p in weak:
        hw += len(re.findall(p, t))
    if re.search(r"\b(nfl|nba|mlb|quarterback|touchdown|playoffs?|coach|roster|dunk)\b", t):
        return -1
    if hs >= 2:
        return 3
    if hs >= 1 and hw >= 1:
        return 3
    if re.search(r"\b(facebook|google|twitter|youtube|instagram|snapchat|netflix|social media|artificial intelligence|virtual reality|smartphone|cyber|algorithm)\b", t):
        return 3
    return -1

def lf_world_governance_elections(text):
    import re
    t = text.lower()
    strong = [r"\bprime minister\b", r"\bparliament\b", r"\belections?\b", r"\bcoalition\b", r"\bprotesters?\b", r"\bprotests?\b", r"\bcoup\b", r"\bsanctions?\b", r"\bregime\b", r"\bhuman rights\b", r"\bgovernment\b", r"\bpresident\b", r"\bministry\b", r"\bembassy\b", r"\bunited nations\b", r"\bnato\b", r"\bdiplomatic\b", r"\bcorruption\b", r"\bgeneral election\b"]
    weak = [r"\bvoters?\b", r"\bvote\b", r"\bopposition\b", r"\bkilled\b", r"\bpolice\b", r"\bleader\b", r"\bamid\b", r"\bmilitary\b", r"\btroops\b", r"\brights\b", r"\bcitizens?\b", r"\bcountry\b"]
    hs = 0
    for p in strong:
        hs += len(re.findall(p, t))
    hw = 0
    for p in weak:
        hw += len(re.findall(p, t))
    if re.search(r"\b(nfl|nba|mlb|quarterback|touchdown|playoffs?|coach|roster)\b", t):
        return -1
    if hs >= 2:
        return 0
    if hs >= 1 and hw >= 1:
        return 0
    return -1

def lf_scitech_bio_health(text):
    import re
    t = text.lower()
    bio = [r"\bbrain\b", r"\bcells?\b", r"\bbacteria\b", r"\bvirus(es)?\b", r"\bgenes?\b", r"\bdna\b", r"\bcancer\b", r"\bdisease\b", r"\bimmune\b", r"\bspecies\b", r"\bevolution\b", r"\bfossils?\b", r"\bancient\b", r"\borganisms?\b", r"\bneuroscience\b", r"\bmicrobes?\b", r"\bantibiotics?\b", r"\bvaccines?\b", r"\bdigestion\b", r"\bpain meds?\b"]
    sci = [r"\bscientists?\b", r"\bstud(y|ies)\b", r"\bexperiment\b", r"\bdiscovery\b", r"\bnew research\b", r"\bscience\b", r"\bphysics\b", r"\bchemistry\b", r"\bastronomers?\b", r"\bmuseum\b", r"\buniverse\b", r"\bplanet\b", r"\btelescope\b", r"\bnasa\b"]
    b = 0
    for p in bio:
        b += len(re.findall(p, t))
    s = 0
    for p in sci:
        s += len(re.findall(p, t))
    if re.search(r"\b(nfl|nba|mlb|quarterback|touchdown|playoffs?|coach|roster)\b", t):
        return -1
    if b >= 2:
        return 3
    if b >= 1 and s >= 1:
        return 3
    return -1

def lf_business_labor_wages(text):
    import re
    t = text.lower()
    terms = [r"\bminimum wage\b", r"\bwage(s)?\b", r"\bworkers?\b", r"\bemployees?\b", r"\blabor\b", r"\bunions?\b", r"\blayoffs?\b", r"\bhiring\b", r"\bworkforce\b", r"\bworkplace\b", r"\bfast-food workers?\b", r"\bgig economy\b", r"\bjob market\b", r"\bunemployment\b", r"\bpaid leave\b", r"\btariffs?\b", r"\bfactory\b", r"\bfactories\b", r"\bovertime\b", r"\bsmall business\b"]
    hits = 0
    for p in terms:
        hits += len(re.findall(p, t))
    if hits >= 2 and not re.search(r"\b(nfl|nba|mlb|quarterback|touchdown|playoffs?|coach|roster|game)\b", t):
        return 2
    return -1

def lf_business_profile_smallbiz(text):
    import re
    t = text.lower()
    if re.search(r"\b(women in business|small business|small-business|entrepreneurs?|mom-and-pop|family-owned|startup founders?)\b", t):
        return 2
    if re.search(r"\b(founder|co-founder|owner)\b", t) and re.search(r"\b(company|ltd|inc|llc|firm|brand|shop|store|restaurant|salon|agency|boutique|studio)\b", t):
        if not re.search(r"\b(app|apps|software|algorithm|smartphone|facebook|google)\b", t):
            return 2
    return -1



def lf_biz_workplace_lex(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:nfl|nba|mlb|nhl|super bowl|world cup|playoffs?|quarterback|touchdown|coach|player|players|league|roster|dunk)\b", t):
        return -1
    if re.search(r"\b(?:twitter|facebook|google|amazon|apple|microsoft|instagram|youtube|netflix|snapchat|patent|patents|innovation|software|algorithm|apps?|smartphone|devices?|internet|online|digital|platform|technology|tech|social media)\b", t):
        if not re.search(r"\b(?:employee|employees|manager|managers|workplace|career|productivity|leadership|hiring|recruiter|resume|promotion|salary|wages|layoffs|office)\b", t):
            return -1
    words = set(re.findall(r"[a-z]+", t))
    strong = {"business","company","companies","corporate","customer","customers","client","clients","employee","employees","manager","managers","boss","bosses","workplace","career","productivity","leadership","marketing","sales","revenue","profit","profits","financial","finance","economy","economic","industry","startup","startups","firm","firms","investor","investors","tax","taxes","retail","brand","brands","budget","hiring","recruiter","resume","promotion","deadline","deadlines","salary","wages","shareholder","shareholders","valuation","earnings","layoffs"}
    soft = {"success","successful","attitude","mindset","habit","habits","motivation","motivated","goal","goals","professional","office","job","jobs","work","project","projects","strategy","interview","coworker","coworkers","meeting","meetings","team","teams","productive","consultant","consulting","entrepreneur","client","clients","customer","customers","manager","boss"}
    other = {"game","games","nfl","nba","playoffs","touchdown","coach","player","players","sports","apple","iphone","google","space","mars","nasa","pope","refugee","refugees","trump","police","election","senate"}
    s = len(words & strong)
    w = len(words & soft)
    o = len(words & other)
    if s == 0:
        return -1
    if o > 0 and s < 2:
        return -1
    score = 2 * s + w
    if score >= 4 and (s >= 2 or w >= 2):
        return 2
    return -1

def lf_world_global_affairs_lex(text):
    import re
    low = text.lower()
    words = set(re.findall(r"[a-z]+", low))
    strong_phrases = ["united nations","human rights","foreign policy","international community","rest of the world","global reputation","world leaders","peace talks","foreign minister","diplomatic relations","international relations","humanitarian crisis","asylum seekers","pope francis","catholic church","north korea","south korea"]
    strong_words = {"refugees","refugee","immigrants","immigrant","immigration","diplomatic","diplomacy","sanctions","treaty","vatican","pope","catholic","ambassador","allies","ally","overseas","abroad","multilateral","geopolitical","korea"}
    context = {"global","international","foreign","world","country","countries","government","authorities","minister","president","leader","leaders","crisis","conflict","peace","human","rights","migration","border"}
    other = {"game","sports","nfl","nba","coach","player","players","apple","iphone","google","space","mars","nasa","marketing","customers","company","companies","business","sales","revenue","profit","stock","stocks","economy","economic","tax"}
    phrase_hits = sum(1 for p in strong_phrases if p in low)
    strong_hits = len(words & strong_words)
    context_hits = len(words & context)
    other_hits = len(words & other)
    if phrase_hits >= 1 and other_hits <= 1:
        return 0
    if strong_hits + phrase_hits >= 2 and context_hits >= 1 and other_hits <= 1:
        return 0
    return -1

def lf_scitech_discovery_ancient(text):
    import re
    words = set(re.findall(r"[a-z]+", text.lower()))
    science = {"science","scientific","scientists","scientist","researchers","researcher","study","studies","discovered","discovery","ancient","archaeology","archaeologists","fossil","fossils","species","evolution","prehistoric","civilization","artifacts","ruins","dinosaurs","museum","excavation","excavated","humans","human","brain","planet","earth","mars","space","nasa","astronomers","astronomy","biology","genome","dna","climate","ocean","universe","cosmos","telescope","asteroid","comet","moon","sun"}
    context = {"new","found","find","findings","ago","years","million","billion","old","life","time","researchers","suggests","shows","reveals","uncovered","scientists"}
    other = {"business","company","companies","marketing","customers","sales","revenue","profit","stock","stocks","economy","economic","tax","jobs","game","sports","nfl","nba","coach","player","players","trump","election","senate","police","pope","refugee"}
    strong_terms = {"ancient","archaeology","archaeologists","fossil","fossils","species","evolution","prehistoric","civilization","artifacts","ruins","dinosaurs","space","nasa","mars","planet","brain","genome","dna","telescope","asteroid","comet","universe","cosmos","museum"}
    s_hits = len(words & science)
    c_hits = len(words & context)
    o_hits = len(words & other)
    strong_hits = len(words & strong_terms)
    if o_hits > 1:
        return -1
    if strong_hits >= 1 and (s_hits >= 2 or c_hits >= 1):
        return 3
    if s_hits >= 3 and c_hits >= 1:
        return 3
    return -1

def lf_biz_career_advice_struct(text):
    import re
    low = text.lower()
    if not any(p in low for p in ("how to", "why", "tips", "advice", "guide", "ways to", "should you", "what to do", "steps to")):
        return -1
    words = set(re.findall(r"[a-z]+", low))
    work = {"manager","managers","boss","bosses","employee","employees","career","productivity","productive","workplace","leadership","customer","customers","client","clients","deadline","deadlines","resume","interview","promotion","coworker","coworkers","meeting","meetings","office","job","jobs","work","business","company","startup","startups","entrepreneur","professional","sales","marketing","hiring","recruiter","salary","wages"}
    success = {"success","successful","attitude","mindset","habit","habits","motivation","motivated","goal","goals","confidence","focus","focusing","brain","iq","talented","talent"}
    other = {"game","sports","nfl","nba","coach","player","players","apple","iphone","google","space","mars","nasa","pope","refugee","trump","police","senate","election","climate"}
    w_hits = len(words & work)
    s_hits = len(words & success)
    o_hits = len(words & other)
    if o_hits > 1:
        return -1
    if w_hits >= 2 or (w_hits >= 1 and s_hits >= 1) or s_hits >= 2:
        return 2
    return -1

def lf_biz_marketing_customers(text):
    import re
    words = set(re.findall(r"[a-z]+", text.lower()))
    core = {"marketing","customers","customer","brand","brands","retail","sales","advertising","consumer","consumers","product","products","pricing","loyalty","ecommerce","packaging","merchandise","store","stores","shopper","shoppers","campaign","campaigns"}
    context = {"business","company","companies","market","industry","revenue","profit","corporate","firm","firms","retailer","retailers","startup","startups","financial","economy","economic","tax","jobs","valuation","earnings"}
    compete = {"game","sports","nfl","nba","coach","player","players","apple","iphone","google","space","mars","pope","refugee","trump","police"}
    c = len(words & core)
    b = len(words & context)
    o = len(words & compete)
    if o > 1:
        return -1
    if c >= 2 and b >= 1:
        return 2
    if c >= 1 and b >= 2:
        return 2
    if "marketing" in words and b >= 1:
        return 2
    return -1



def lf_scitech_study_effect_pattern(text):
    import re
    t = text.lower()
    study = r"(new study|study (shows|finds|suggests|reveals|says)|research (shows|suggests|finds|reveals)|scientists (found|say|discovered|have found)|according to a (new )?study|a new study|clinical trial|experiment|experiments)"
    if re.search(r"\b" + study + r"\b", t):
        return 3
    sci = ("scientists", "psychology", "psychologists", "behavioral", "behavioural", "brain", "brains", "species", "evolution", "asteroid", "telescope", "quantum", "fossil", "fossils", "laboratory", "molecule", "molecules", "microbes", "bacteria", "neuroscience")
    hits = 0
    for w in sci:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            hits += 1
    if hits >= 2:
        return 3
    return -1

def lf_world_casualty_disaster_lex(text):
    import re
    t = text.lower()
    strong = ("killed", "died", "death toll", "dead", "wounded", "shooting", "gunman", "shooter", "blast", "explosion", "bomb", "collapse", "collapsed", "fatalities", "casualties", "flood", "typhoon", "landslide", "wildfire", "refugees", "survivors")
    weak = ("injured", "attack", "missing", "rescue", "rescuers", "evacuated", "evacuation", "authorities", "police", "officials", "mosque", "ambulance")
    s_hits = 0
    for w in strong:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            s_hits += 1
    w_hits = 0
    for w in weak:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            w_hits += 1
    if s_hits >= 2:
        return 0
    if s_hits >= 1 and w_hits >= 2:
        return 0
    return -1

def lf_biz_economy_trade_lex(text):
    import re
    t = text.lower()
    terms = ("economy", "economic", "tariff", "tariffs", "trade war", "exports", "imports", "unemployment", "inflation", "recession", "federal reserve", "gdp", "manufacturing", "fiscal", "deficit", "subsidies", "stimulus", "jobs report", "labor market", "wages", "workers", "corporate", "regulations", "deregulation", "small business", "job growth")
    strong = ("economy", "economic", "tariff", "tariffs", "trade war", "unemployment", "inflation", "recession", "federal reserve", "gdp", "exports", "imports", "jobs report", "labor market", "fiscal", "deficit", "subsidies", "stimulus")
    hits = 0
    for w in terms:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            hits += 1
    if hits >= 2 and any(re.search(r"\b" + re.escape(s) + r"\b", t) for s in strong):
        return 2
    return -1

def lf_biz_market_consumer_struct(text):
    import re
    t = text.lower()
    if len(text) < 150:
        return -1
    terms = ("company", "companies", "firm", "firms", "business", "businesses", "startup", "startups", "industry", "corporate", "investors", "investment", "revenue", "profit", "profits", "sales", "customers", "consumers", "market", "hiring", "layoffs", "merger", "acquisition", "brand", "brands", "small business", "entrepreneur", "retail", "employers", "employees", "workplace", "career", "careers", "interview", "resume", "salary", "marketing")
    hits = 0
    for w in terms:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            hits += 1
    if hits < 2:
        return -1
    if "?" in text or "how to" in t or " you " in t or "your " in t:
        return 2
    return -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geo_lexicon, lf_scitech_internet_platforms, lf_world_governance_elections, lf_scitech_bio_health, lf_business_labor_wages, lf_business_profile_smallbiz, lf_biz_workplace_lex, lf_world_global_affairs_lex, lf_scitech_discovery_ancient, lf_biz_career_advice_struct, lf_biz_marketing_customers, lf_scitech_study_effect_pattern, lf_world_casualty_disaster_lex, lf_biz_economy_trade_lex, lf_biz_market_consumer_struct]
