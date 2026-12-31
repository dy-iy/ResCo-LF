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




def lf_world_geo_conflict_lex(text):
    import re
    t = text.lower()
    world_terms = ["north korea", "south korea", "korea", "nuclear", "missile", "missiles", "military", "protesters", "protests", "authorities", "officials", "government", "minister", "president", "election", "parliament", "refugees", "killed", "murdered", "attack", "bombing", "ceasefire", "sanctions", "summit", "troops", "rights", "rohingya", "myanmar", "syria", "iran", "iraq", "afghanistan", "pakistan", "ukraine", "russia", "israel", "palestinian", "border", "crisis", "security forces", "united nations", "foreign minister", "prime minister"]
    rival_terms = ["game", "team", "player", "coach", "season", "championship", "company", "business", "marketing", "financial", "economy", "stock", "startup", "software", "device", "facebook", "google", "science", "study"]
    wh = 0
    for w in world_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            wh += 1
    rh = 0
    for w in rival_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            rh += 1
    if wh >= 2 and wh > rh:
        return 0
    return -1

def lf_business_workplace_lex(text):
    import re
    t = text.lower()
    biz_terms = ["business", "company", "companies", "corporate", "marketing", "jobs", "job cuts", "workers", "employees", "customers", "financial", "economy", "tax", "taxes", "wall st", "wall street", "banks", "bank", "investment", "investors", "profit", "profits", "revenue", "sales", "startup", "startups", "entrepreneur", "founder", "industry", "market", "shares", "stocks", "merger", "acquisition", "layoffs", "hiring", "wages", "salaries", "retail", "manufacturing", "trade", "tariff", "small business", "business owner", "workforce", "shareholders", "earnings", "ceo", "executive", "consumers", "shoppers"]
    rival_terms = ["patent", "patents", "innovation", "innovative", "invention", "inventor", "technology", "tech", "software", "internet", "online", "website", "web", "digital", "data", "algorithm", "product", "products", "service", "services", "platform", "platforms", "twitter", "facebook", "google", "apple", "microsoft", "amazon", "nasa", "moon", "space", "science", "scientist", "research", "study", "brain", "device", "cyber", "game", "games", "team", "teams", "player", "players", "athlete", "athletes", "coach", "season", "championship", "football", "basketball", "baseball", "soccer", "sports", "olympic", "olympics", "ncaa", "league", "match", "korea", "military", "protesters", "killed", "refugees", "election", "minister"]
    bh = 0
    for w in biz_terms:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            bh += 1
    rh = 0
    for w in rival_terms:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            rh += 1
    if bh < 2 or bh <= rh:
        return ABSTAIN
    brand_terms = ["twitter", "facebook", "google", "apple", "microsoft", "amazon"]
    has_brand = False
    for b in brand_terms:
        if re.search(r"\b" + re.escape(b) + r"\b", t):
            has_brand = True
    hard_fin = ["profit", "profits", "revenue", "earnings", "merger", "acquisition", "layoffs", "tariff", "economy", "bankruptcy", "ipo", "wages", "salaries", "tax"]
    has_hard = False
    for w in hard_fin:
        if re.search(r"\b" + re.escape(w) + r"\b", t):
            has_hard = True
    if has_brand and not has_hard:
        return ABSTAIN
    return 2

def lf_scitech_discovery_lex(text):
    import re
    t = text.lower()
    sci_terms = ["science", "scientific", "scientists", "study", "studies", "research", "discovery", "discovered", "experiment", "space", "nasa", "telescope", "planet", "planets", "galaxy", "universe", "earth", "species", "evolution", "dna", "gene", "genes", "cells", "brain", "ancient", "fossil", "bones", "medical", "medicine", "meds", "vaccine", "disease", "patients", "technology", "technologies", "internet", "cyber", "software", "app", "apps", "computer", "computers", "robot", "robots", "artificial intelligence", "virtual reality", "google", "facebook", "twitter", "apple", "microsoft"]
    rival_terms = ["game", "team", "player", "coach", "season", "championship", "company", "business", "marketing", "financial", "economy", "stock", "startup", "korea", "military", "protesters", "killed", "refugees", "election", "president", "minister"]
    sh = 0
    for w in sci_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            sh += 1
    rh = 0
    for w in rival_terms:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            rh += 1
    if sh >= 2 and sh > rh:
        return 3
    return -1

def lf_business_founder_pattern(text):
    import re
    t = text.lower()
    profile = r'\b(founder|co-founder|cofounder|entrepreneur|startup|start-up|small business|business owner|managing director|women in business|in business|q&a with|cmo|chief marketing officer)\b'
    biz = r'\b(company|companies|firm|agency|business|clients|customers|employees|marketing|brand|launched|acquired|acquisition|revenue|sales|services|consulting|training|development|group|ltd|inc)\b'
    if re.search(profile, t) and re.search(biz, t):
        return 2
    return -1

def lf_world_authority_pattern(text):
    import re
    t = text.lower()
    violence = r'\b(killed|murdered|slain|shot dead|stabbing|bombing|attack|attacks|militant|militants|insurgent|insurgents|terrorism|terrorist|terrorists|rape|raped|abducted|kidnapped|refugee|refugees|protest|protests|protester|protesters|crackdown|airstrike|missile|missiles)\b'
    context = r'\b(police|authorities|officials|government|minister|president|army|military|court|united nations|north korea|south korea|myanmar|rohingya|pakistan|afghanistan|syria|iraq|iran|israel|palestinian|ukraine|russia|nigeria|kenya|somalia|yemen|libya|turkey|india|bangladesh|sri lanka|philippines|indonesia|mexico|brazil|venezuela)\b'
    if re.search(violence, t) and re.search(context, t):
        return 0
    return -1



def lf_new_tech_platform_lex(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z][a-z'-]+", t))
    strong_w = {"facebook", "google", "apple", "twitter", "youtube", "instagram", "snapchat", "amazon", "microsoft", "netflix", "iphone", "android", "smartphone", "smartphones", "app", "apps", "software", "algorithm", "algorithms", "hacker", "hackers", "cyber", "cybersecurity", "malware", "encryption", "password", "passwords", "website", "websites", "internet", "digital", "gadget", "gadgets", "device", "devices", "streaming", "robot", "robots", "drone", "drones", "tech", "technology"}
    strong_phr = ["social media", "data breach", "silicon valley", "self-driving", "virtual reality", "artificial intelligence", "tech company", "user data", "tech giant"]
    weak_w = {"user", "users", "privacy", "data", "platform", "platforms", "profile", "post", "posts", "update", "updates", "account", "accounts", "mobile", "screen", "video", "videos", "web", "network", "networks", "computer", "computers", "phone", "phones", "camera", "wearable", "wireless", "chip", "chips", "server", "servers", "browser", "email", "online", "cloud"}
    s = len(words & strong_w) + sum(1 for p in strong_phr if p in t)
    w = len(words & weak_w)
    if s >= 1 and s * 2 + w >= 4:
        return 3
    return -1

def lf_new_world_rights_lex(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z][a-z'-]+", t))
    strong_w = {"tribunal", "genocide", "asylum", "refugee", "refugees", "sanctions", "parliament", "ambassador", "diplomat", "diplomats", "treaty", "protesters", "demonstrators", "lawmakers", "deportation", "deported", "immigration", "immigrants", "authorities", "troops", "airstrike", "militants", "insurgents", "ministry", "referendum", "coup", "embassy", "massacre", "extremists", "militia", "coalition", "election", "elections", "humanitarian", "diplomatic"}
    strong_phr = ["human rights", "supreme court", "prime minister", "foreign minister", "united nations", "european union", "war crimes", "death penalty", "far right", "pope francis", "international court", "security council", "state department", "white house", "police said", "police officer", "law enforcement", "presidential"]
    weak_w = {"police", "officials", "official", "court", "courts", "judge", "killed", "died", "murder", "arrested", "arrest", "ban", "banned", "law", "laws", "rights", "protest", "protests", "violence", "attack", "attacks", "victims", "crisis", "minister", "country", "countries", "nation", "nations", "government", "president", "world", "foreign", "international", "vote", "voters", "campaign", "military", "border", "residents", "citizens"}
    s = len(words & strong_w) + sum(1 for p in strong_phr if p in t)
    w = len(words & weak_w)
    if s >= 1 and s * 2 + w >= 4:
        return 0
    return -1

def lf_new_sports_media_lex(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z][a-z'-]+", t))
    strong_w = {"touchdown", "touchdowns", "dunk", "dunks", "drafted", "rookie", "rookies", "quarterback", "pitcher", "goalkeeper", "striker", "midfielder", "halftime", "playoffs", "bracket", "roster", "mvp", "recap", "defeats", "routs", "rebounds"}
    strong_phr = ["highlight reel", "free agent", "final score", "box score", "all-star", "game-winning", "buzzer beater", "walk-off", "vs."]
    weak_w = {"game", "games", "win", "wins", "won", "team", "teams", "player", "players", "coach", "coaches", "season", "championship", "tournament", "score", "scores", "scored", "fans", "athlete", "athletes", "league", "match", "matches", "round", "semifinal", "finals", "victory", "defeat", "injured", "injury", "traded", "trade", "draft", "sports", "sport", "title", "titles", "assist", "assists", "goal", "goals", "ncaa", "playoff", "jersey", "stadium", "arena", "referee", "penalty", "overtime"}
    s = len(words & strong_w) + sum(1 for p in strong_phr if p in t)
    w = len(words & weak_w)
    if s >= 1 and s * 2 + w >= 4:
        return 1
    return -1

def lf_new_business_advice_struct(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z][a-z'-]+", t))
    topic = {"career", "careers", "job", "jobs", "work", "working", "boss", "manager", "managers", "office", "salary", "interview", "interviews", "hiring", "company", "companies", "business", "money", "client", "clients", "customer", "customers", "employee", "employees", "worker", "workers", "productivity", "negotiate", "negotiation", "market", "invest", "investing", "budget", "conference", "conferences", "resume", "promotion", "freelance", "entrepreneur", "startup"}
    advice_phr = ["how to", "here's how", "ways to", "way to", "tips for", "guide to", "reasons to", "steps to", "you should", "you can", "you need", "your career", "your job", "your money", "your boss", "your time", "don't "]
    tc = len(words & topic)
    ac = sum(1 for p in advice_phr if p in t)
    second = ("you " in t or "your " in t or "you're" in t)
    if tc >= 2 and ac >= 1 and second:
        return 2
    return -1



def lf_biz_economy_workforce_lex(text):
    import re
    t = text.lower()
    strong = ["business","businesses","company","companies","corporate","economy","economic","jobs","job market","workers","worker","unemployment","wages","wage","tax","taxes","inflation","recession","gdp","trade","tariff","manufacturing","industry","customers","consumer","consumers","wall street","stock market","stocks","shares","investors","investment","bank","banks","federal reserve","interest rates","small business","retail","sales","revenue","profit","profits","merger","acquisition","startup","entrepreneur","employer","employers","hiring","layoffs"]
    score = 0
    hits = 0
    for w in strong:
        if w in t:
            hits += 1
            score += 2
    tail = t[int(len(t) * 0.6):]
    for w in strong:
        if w in tail:
            score += 1
    neg = ["game","season","coach","player","athlete","touchdown","home run","world cup","president","minister","killed","police","military","war","virus","vaccine","software","device","gadget","facebook","google","apple"]
    for w in neg:
        if w in t:
            score -= 2
    return 2 if score >= 4 and hits >= 2 and score > 0 else -1

def lf_world_crisis_governance_lex(text):
    import re
    t = text.lower()
    core = ["president","prime minister","government","authorities","officials","police","ministry","minister","election","parliament","protest","protests","crisis","disaster","fire","flames","blaze","explosion","attack","killed","died","injured","infections","infection","virus","coronavirus","pandemic","outbreak","lockdown","quarantine","shutdown","border","refugee","refugees","military","troops","rebels","militants","sanctions","summit","treaty","diplomat","diplomatic","foreign minister","united nations","residents","citizens","deaths"]
    score = 0
    hits = 0
    for w in core:
        if w in t:
            hits += 1
            score += 2
    neg = ["business","company","stock","market","investor","profit","game","season","coach","player","athlete","touchdown","software","device","app","facebook","google","apple"]
    for w in neg:
        if w in t:
            score -= 2
    return 0 if score >= 4 and hits >= 2 and score > 0 else -1

def lf_scitech_nature_archaeology_lex(text):
    import re
    t = text.lower()
    fields = ["scientists","researchers","study","studies","research","discovered","discovery","discoveries","findings","fossil","fossils","species","ancient","archaeology","archaeologist","archaeologists","museum","remains","skeleton","dna","evolution","evolutionary","animal","animals","insects","spiders","birds","brain","humans","neanderthal","dinosaur","dinosaurs","excavation","artifacts","artefacts","mummy","tombs","tomb","cave","prehistoric","years ago"]
    strong = ["fossil","fossils","species","ancient","archaeology","archaeologist","archaeologists","museum","skeleton","dna","evolution","evolutionary","neanderthal","dinosaur","dinosaurs","excavation","artifacts","artefacts","prehistoric"]
    score = 0
    hits = 0
    for w in fields:
        if w in t:
            hits += 1
            score += 2 if w in strong else 1
    if re.search(r"\b(new research|study (shows|finds|suggests)|researchers? (say|found|discover|suggest)|scientists? (say|found|discover|suggest))\b", t):
        score += 2
    neg = ["president","government","police","killed","war","military","election","business","company","stock","market","game","season","coach","player","athlete","touchdown"]
    for w in neg:
        if w in t:
            score -= 2
    return 3 if score >= 3 and hits >= 2 and score > 0 else -1

def lf_biz_question_advice_struct(text):
    import re
    t = text.lower()
    if "?" not in text:
        return -1
    domain = ["business","businesses","career","job","jobs","company","companies","corporate","customer","customers","marketing","sales","leader","leaders","leadership","manager","management","employee","employees","entrepreneur","startup","productivity","finance","invest","investor","profit","budget","market","economy","economic","workplace","sustainability","sustainable","innovation","success","attitude","judgment","habit","habits","goal","goals"]
    hits = 0
    for w in domain:
        if w in t:
            hits += 1
    if hits < 1:
        return -1
    advice = re.search(r"\b(you|your|we|our|us|i|my)\b", t) is not None
    question_start = re.match(r"\s*(is|are|can|could|should|do|does|why|how|what|when|where|who|will|would)\b", t) is not None
    if not (advice or question_start):
        return -1
    if hits < 2 and not (advice and question_start):
        return -1
    other = ["game","coach","player","team","president","police","killed","war","military","software","device","app","facebook","google","apple"]
    o = 0
    for w in other:
        if w in t:
            o += 1
    if o >= hits + 1:
        return -1
    return 2

def lf_biz_career_leadership_lex(text):
    import re
    t = text.lower()
    core = ["career","leadership","manager","management","employee","employees","workplace","productivity","entrepreneur","entrepreneurs","startup","startups","hiring","recruit","resume","salary","mentor","mentoring","professional","work-life","work life","company culture","team building","business owner","small business"]
    growth = ["customer","customers","marketing","branding","sales","strategy","profit","profitable","revenue","budget","invest","investor","investors","success","successful","goal","goals","habit","habits","decision","decisions","judgment","innovation","creative","creativity"]
    score = 0
    hits = 0
    for w in core:
        if w in t:
            score += 2
            hits += 1
    for w in growth:
        if w in t:
            score += 1
            hits += 1
    if re.search(r"\b(why|how|can|should|is|are|do|does)\b", t) and "?" in text:
        score += 1
    neg = ["game","season","coach","athlete","athletes","championship","president","minister","police","killed","military","war","virus","vaccine","software","device","gadget","app"]
    for w in neg:
        if w in t:
            score -= 2
    return 2 if score >= 4 and hits >= 2 and score > 0 else -1

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_world_geo_conflict_lex, lf_business_workplace_lex, lf_scitech_discovery_lex, lf_business_founder_pattern, lf_world_authority_pattern, lf_new_tech_platform_lex, lf_new_world_rights_lex, lf_new_sports_media_lex, lf_new_business_advice_struct, lf_biz_economy_workforce_lex, lf_world_crisis_governance_lex, lf_scitech_nature_archaeology_lex, lf_biz_question_advice_struct, lf_biz_career_leadership_lex]
