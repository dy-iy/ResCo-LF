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
    if re.search(r'\btakeover\s+of\s+(?:a|an|the)\s+(?:town|city|village|region|area|country|government|power|province)\b', t):
        return ABSTAIN
    if re.search(r'\b(?:military|rebel|rebels|guerrilla|insurgent|armed)\s+takeover\b', t):
        return ABSTAIN
    tech = re.search(r'\b(?:software|computer|computers|internet|blogging|search engine|microchip|semiconductor|cybersecurity|operating system)\b', t)
    core_fin = re.search(r'\b(?:acquisition|merger|buyout|takeover bid|stake|dividend|ipo|quarterly|profit|revenue|earnings|sales|analyst|chief executive|board of directors)\b', t)
    if tech and not core_fin:
        return ABSTAIN
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'acquisition', 'merger', 'buyout', 'stake', 'quarterly', 'dividend', 'analyst', 'nasdaq', 'nyse', 'ipo', 'chief executive', 'board of directors', 'takeover']
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'stake', 'dividend', 'nasdaq', 'nyse', 'ipo', 'quarterly']
    n = 0
    s = 0
    for w in terms:
        pat = r'\b' + w.replace(' ', r'\s+') + r'\b'
        if re.search(pat, t):
            n += 1
    for w in strong:
        if re.search(r'\b' + w + r'\b', t):
            s += 1
    if s >= 1 or n >= 3:
        return 2
    return ABSTAIN



def lf_tech_consumer_digital(text):
    import re
    t = text.lower()
    strong = [r'\bvideo game', r'\bgame console\b', r'\bhandheld\b', r'\bnintendo\b', r'\bplaystation\b', r'\bxbox\b', r'\bgame boy\b', r'\bgamecube\b', r'\bdvd\b', r'\boptical disc\b', r'\bhd dvd\b', r'\bblu-?ray\b', r'\bmp3 player\b', r'\bdigital camera\b', r'\bpda\b', r'\bsmartphone\b', r'\bcell ?phone\b', r'\bwi-?fi\b', r'\bbluetooth\b', r'\bsemiconductor\b', r'\bmicroprocessor\b', r'\bchip ?maker\b', r'\bflash memory\b', r'\bmemory card\b', r'\blcd\b', r'\bplasma (?:tv|display|screen)\b']
    n = 0
    for p in strong:
        if re.search(p, t):
            n += 1
    biz = [r'\bprofit', r'\brevenue', r'\bearnings\b', r'\bshares\b', r'\bpercent\b', r'\bquarter\b', r'\bbankrupt', r'\bmerger\b']
    b = 0
    for p in biz:
        if re.search(p, t):
            b += 1
    if n >= 1:
        if b >= 1 and n == 1:
            return -1
        return 3
    tech_terms = [r'\btechnology\b', r'\bdigital\b', r'\bdevice\b', r'\bscreen\b', r'\bhardware\b', r'\bonline\b', r'\busers?\b', r'\bmobile\b', r'\bphones?\b', r'\bvideo\b', r'\bmusic\b', r'\bgame\b', r'\bweb\b', r'\bwindows\b', r'\blinux\b', r'\bserver\b', r'\bnetwork\b', r'\bspace\b', r'\bsatellite\b', r'\bscientists?\b', r'\bresearchers?\b', r'\bstudy\b', r'\bversion\b', r'\blaunch(?:ed|es)?\b']
    c = 0
    for p in tech_terms:
        if re.search(p, t):
            c += 1
    if c >= 3:
        return 3
    return -1

def lf_sports_team_personnel(text):
    import re
    t = text.lower()
    terms = [r'\bcoach\b', r'\bhead coach\b', r'\bhitting coach\b', r'\bpitching coach\b', r'\bassistant coach\b', r'\bgeneral manager\b', r'\bfree agent\b', r'\bdraft pick\b', r'\broster\b', r'\bfranchise\b']
    team_ctx = [r'\bteam\b', r'\bclub\b', r'\bleague\b', r'\bseason\b', r'\bgame\b', r'\bnba\b', r'\bnfl\b', r'\bmlb\b', r'\bnhl\b', r'\bncaa\b', r'\bbaseball\b', r'\bfootball\b', r'\bbasketball\b', r'\bhockey\b', r'\btennis\b', r'\bgolf\b', r'\bplayoffs?\b', r'\bcup\b', r'\btournament\b', r'\byankees\b', r'\bmets\b', r'\bsox\b']
    n = 0
    for p in terms:
        if re.search(p, t):
            n += 1
    c = 0
    for p in team_ctx:
        if re.search(p, t):
            c += 1
    if n >= 1 and c >= 1:
        return 1
    return -1

def lf_business_finance_markets(text):
    import re
    t = text.lower()
    strong = [r'\bstocks?\b', r'\bshares\b', r'\bshareholders?\b', r'\binvestors?\b', r'\bwall street\b', r'\bnasdaq\b', r'\bdow jones\b', r'\bequities\b', r'\bstock market\b', r'\bstock exchange\b', r'\bmarket capitali[sz]ation\b']
    n = 0
    for p in strong:
        if re.search(p, t):
            n += 1
    if n >= 2:
        return 2
    money = [r'\bpercent\b', r'\bbillion\b', r'\bmillion\b', r'\bprofit', r'\brevenue', r'\bsales\b', r'\bearnings\b', r'\bcompany\b', r'\bcorp\b']
    m = 0
    for p in money:
        if re.search(p, t):
            m += 1
    if n >= 1 and m >= 2:
        return 2
    if re.search(r'\breuters\b', t) and n >= 1 and m >= 1:
        return 2
    return -1

def lf_business_retail_consumer(text):
    import re
    t = text.lower()
    anchors = ['retail', 'shopper', 'consumer', 'holiday shopping', 'merchant', 'supermarket', 'department store', 'chain store', 'mall', 'e-commerce']
    extra = ['sales', 'discount', 'outlet', 'store', 'chain', 'shop', 'purchase', 'spending', 'thanksgiving', 'christmas', 'confidence', 'index', 'brand']
    a = 0
    for w in anchors:
        if w in t:
            a += 1
    e = 0
    for w in extra:
        if w in t:
            e += 1
    if a >= 1 and e >= 2:
        return 2
    if a >= 2:
        return 2
    if 'consumer confidence' in t or 'holiday shopping season' in t or 'retail sales' in t:
        return 2
    return -1



def lf_sports_scoreline_pattern(text):
    import re
    t = text
    if re.search(r"\b(scored|scoring|score|had|added|finished with)\s+\d{1,3}\s+points?\b", t, re.I):
        return 1
    if re.search(r"\b\d{1,3}\s*-\s*\d{1,3}\b", t):
        if re.search(r"\b(victory|win|wins|won|loss|losses|defeat|beat|beats|downed|topped|routed|tie|draw|overtime|final|season|game|night)\b", t, re.I):
            return 1
    if re.search(r"\b\d{1,3}\s+points?\s+and\s+\d{1,3}\s+(rebounds?|assists?)\b", t, re.I):
        return 1
    return -1

def lf_world_violence_officials(text):
    import re
    t = text.lower()
    v = re.findall(r"\b(killed|killing|wounded|gunmen|insurgents?|militants?|guerrillas?|car bombs?|suicide bomb\w*|bombings?|explosion|clashes?|raid|offensive|troops|soldiers|peacekeepers?|hostages?|kidnap\w*|abduct\w*|cease-?fire|militias?)\b", t)
    a = re.findall(r"\b(officials? said|government official|security official|ministry|spokesman|spokesperson|provincial|governor|border|forces|police said|residents said|witnesses said)\b", t)
    if len(v) >= 2:
        return 0
    if len(v) >= 1 and len(a) >= 1:
        return 0
    if re.search(r"\b(baghdad|fallujah|kabul|afghanistan|iraq|gaza|darfur|sudan|haiti|mogadishu)\b", t):
        if re.search(r"\b(government|military|security|police|fighters|troops|peace|talks|election|border|leader|killed|attack|minister|president)\b", t):
            return 0
    return -1

def lf_sports_game_vocabulary(text):
    import re
    t = text.lower()
    if re.search(r"\b(?:touchdowns?|quarterbacks?|pitchers?|innings?|home runs?|free throws?|three-pointers?|halftime|playoffs?|postseason|goalkeeper|midfielder|wickets?|birdies?|shutout|hat trick|slam dunk|dunks?|doubleheader)\b", t):
        return 1
    if re.search(r"\b(?:assists?|overtime|knockout)\b", t) and re.search(r"\b(?:game|team|coach|season|match|player|scoring|cup|championship|league|tournament)\b", t):
        return 1
    return ABSTAIN

def lf_business_bankruptcy_labor(text):
    import re
    t = text.lower()
    if re.search(r"\b(bankruptcy|bankrupt|chapter 11|chapter 7|liquidation|creditors?|insolven\w*|receivership|bondholders?|laid off|layoffs?|job cuts?|workforce reduction|severance|restructur\w*|debt default|defaulted)\b", t):
        return 2
    if re.search(r"\b(cut|cutting|shed|eliminat\w+)\s+(?:\w+\s+){0,3}(jobs|positions|workers|employees)\b", t):
        if re.search(r"\b(company|corp|inc|firm|plant|factory|workers|employees|union)\b", t):
            return 2
    return -1

def lf_business_macro_indicators(text):
    import re
    t = text.lower()
    if not re.search(r"\b(inflation|consumer price|producer price|interest rates?|central bank|federal reserve|gdp|gross domestic|trade deficit|trade surplus|budget deficit|current account|unemployment rate|jobless rate|consumer confidence|economic growth|recession|monetary policy|fiscal policy)\b", t):
        return -1
    if re.search(r"\b(economy|economic|percent|growth|rates?|prices?|deficit|surplus|policy|bank|market|quarter|year|billion|million|debt|currency|dollar|euro|yen)\b", t):
        return 2
    return -1



def lf_new_tech_web_digital_services(text):
    import re
    t = text.lower()
    if re.search(r'&lt;|&gt;|&amp;', t) and re.search(r'\b(tech|technology|telco|telcos|mobile|web|online|network|microsoft|game|games|digital|broadband|wireless|security|users)\b', t):
        return 3
    if re.search(r'\b(nba|nfl|mlb|nhl|touchdown|quarterback|inning|playoff|championship|coach|player|team|cup|league|match|tournament)\b', t):
        if not re.search(r'\b(web|online|users|spam|microsoft|windows|mobile|technology|digital|browser|server|network|security)\b', t):
            return -1
    high = ["website", "web site", "web", "online", "users", "spam", "browser", "server", "network", "security", "virus", "malware", "domain", "search engine", "e-commerce", "broadband", "wireless", "mobile phone", "handset", "messaging", "download", "platform", "microsoft", "windows", "linux", "yahoo", "google", "aol", "telco", "telcos", "gadget", "digital", "technology", "version", "space"]
    mid = ["email", "e-mail", "application", "service", "services", "music", "camera", "phone", "phones", "device", "devices", "chip", "chips", "processor", "data", "file", "files", "system", "systems", "user"]
    h = 0
    m = 0
    for w in high:
        if re.search(r'\b' + w + r'\b', t):
            h += 1
    for w in mid:
        if re.search(r'\b' + w + r'\b', t):
            m += 1
    if h >= 1 and (h + m) >= 2:
        return 3
    if h >= 2:
        return 3
    if h == 0 and m >= 3 and re.search(r'\b(service|services|system|systems|data|device|devices)\b', t):
        return 3
    return -1

def lf_new_business_corporate_terms(text):
    import re
    t = text.lower()
    if re.search(r'\b(nba|nfl|mlb|nhl|touchdown|quarterback|inning|playoff|championship|coach|player|players|team|teams|cup|league|match|tournament|goal)\b', t):
        return -1
    high = ["acquisition", "merger", "shareholders", "dividend", "buyout", "takeover", "revenue", "profit", "earnings", "fiscal", "nasdaq", "nyse", "wall street", "chief executive", "stock", "shares", "securities", "investors", "investment", "bond", "debt", "ipo", "valuation", "tender offer"]
    mid = ["billion", "million", "percent", "company", "corporation", "corp", "ltd", "deal", "contract", "sales", "prices", "price", "cost", "market", "financial", "economy", "economic", "business", "industry", "retail", "consumer", "manufacturer", "supplier", "customer"]
    h = 0
    m = 0
    for w in high:
        if re.search(r'\b' + w + r'\b', t):
            h += 1
    for w in mid:
        if re.search(r'\b' + w + r'\b', t):
            m += 1
    if h >= 1 and (h + m) >= 2:
        return 2
    if m >= 3:
        return 2
    return -1

def lf_new_sports_injury_roster(text):
    import re
    t = text.lower()
    if "sports network" in t:
        return 1
    strong = ["disabled list", "injured reserve", "out for the season", "sidelined", "free agent", "head coach", "surgery", "arthroscopic", "sprained", "fractured", "torn ligament", "torn muscle", "roster", "waived", "draft pick", "traded"]
    context = ["team", "player", "players", "coach", "season", "game", "club", "league", "match", "cup", "tournament", "championship", "playoff", "quarterback", "pitcher", "outfielder", "guard", "forward", "center", "defender", "goalie"]
    s = 0
    for w in strong:
        if re.search(r'\b' + w + r'\b', t):
            s += 1
    c = 0
    for w in context:
        if re.search(r'\b' + w + r'\b', t):
            c += 1
    if s >= 2:
        return 1
    if s >= 1 and c >= 1:
        return 1
    if c >= 2 and re.search(r'\b(surgery|injured|injury|roster|coach|season|signed|waived|traded)\b', t):
        return 1
    return -1

def lf_new_business_market_movement(text):
    import re
    t = text.lower()
    if re.search(r'\b(nba|nfl|mlb|nhl|touchdown|quarterback|inning|playoff|championship|coach|player|team|cup|league|match|tournament|goal)\b', t):
        return -1
    if re.search(r'\b(oil prices|crude oil|crude|barrel|barrels|opec|gasoline|gas prices|dow jones|nasdaq|s&p|futures|commodities|trading|stock market|stock index|shares fell|shares rose|stocks fell|stocks rose|prices fell|prices rose|prices hit|prices dropped|prices surged|prices climbed|percent lower|percent higher|closed lower|closed higher)\b', t):
        return 2
    if re.search(r'\b(fell|rose|gained|dropped|slumped|surged|declined|advanced|climbed)\b', t) and re.search(r'\b(stock|stocks|shares|prices|market|index|dollar|euro|yen|currency|oil|gold|bond|bonds)\b', t):
        return 2
    if re.search(r'\b(profit|revenue|sales|earnings|billion|million|percent)\b', t) and re.search(r'\b(quarter|fiscal|year|company|corp|industry|economy|financial)\b', t):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_tech_consumer_digital, lf_sports_team_personnel, lf_business_finance_markets, lf_business_retail_consumer, lf_sports_scoreline_pattern, lf_world_violence_officials, lf_sports_game_vocabulary, lf_business_bankruptcy_labor, lf_business_macro_indicators, lf_new_tech_web_digital_services, lf_new_business_corporate_terms, lf_new_sports_injury_roster, lf_new_business_market_movement]
