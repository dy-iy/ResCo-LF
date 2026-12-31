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
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'stake', 'dividend', 'quarterly']
    weak = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'analyst', 'chief executive', 'board of directors', 'nasdaq', 'nyse', 'ipo']
    s = 0
    for w in strong:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            s += 1
    n = s
    for w in weak:
        if re.search(r'\b' + re.escape(w) + r'\b', t):
            n += 1
    if s >= 1 or n >= 3:
        return 2
    return -1



def lf_tech_gadgets_formats(text):
    t = text.lower()
    strong = ['video game', 'video games', 'game console', 'game maker', 'handheld', 'hd dvd', 'blu-ray', 'blu ray', 'digital camera', 'cell phone', 'cell phones', 'mobile phone', 'mobile phones', 'smartphone', 'smartphones', 'broadband', 'wi-fi', 'wifi', 'mp3', 'digital music', 'high-definition', 'high definition', 'flat-panel', 'flat panel', 'flat screen', 'set-top box', 'digital video recorder', 'satellite radio', 'semiconductor', 'microchip', 'chipmaker', 'chip maker', 'optical disc', 'next-generation dvd', 'portable media', 'open-source', 'open source', 'linux', 'web browser', 'operating system', 'desktop market', 'game playing', 'pda', 'dvr']
    for w in strong:
        if w in t:
            return 3
    weak = ['console', 'download', 'downloads', 'streaming', 'wireless', 'plasma', 'lcd', 'processor', 'hard drive', 'memory card', 'gadget', 'gadgets', 'bandwidth', 'firmware', 'megapixel', 'multimedia']
    wc = 0
    for w in weak:
        if w in t:
            wc += 1
    if wc >= 2:
        return 3
    return -1

def lf_sports_personnel(text):
    import re
    t = text.lower()
    strong = ['head coach', 'hitting coach', 'pitching coach', 'batting coach', 'offensive coordinator', 'defensive coordinator', 'free agent', 'disabled list', 'training camp', 'general manager', 'roster move', 'lineup card', 'nfl draft', 'nba draft']
    for w in strong:
        if w in t:
            return 1
    if re.search(r'hired\b[^.]{0,80}\b(?:coach|manager)', t):
        return 1
    personnel = ['coach', 'coaches', 'manager', 'hired', 'fired', 'signed', 'contract', 'roster', 'lineup', 'draft', 'traded', 'waived', 'injured', 'injury', 'offseason', 'preseason']
    ctx = ['team', 'teams', 'club', 'clubs', 'season', 'league', 'game', 'games', 'football', 'basketball', 'baseball', 'hockey', 'tennis', 'golf', 'nfl', 'nba', 'mlb', 'nhl', 'pga', 'nascar', 'stadium', 'fans', 'playoff', 'playoffs', 'tournament', 'match', 'victory', 'points', 'scored', 'innings', 'touchdown', 'goals', 'rebounds', 'pitcher', 'quarterback']
    pc = 0
    for w in personnel:
        if w in t:
            pc += 1
    cc = 0
    for w in ctx:
        if w in t:
            cc += 1
    if pc >= 1 and cc >= 1:
        return 1
    return -1

def lf_business_retail_consumer(text):
    t = text.lower()
    retail = ['retailer', 'retailers', 'retail', 'consumer confidence', 'consumer spending', 'holiday shopping', 'shopping season', 'same-store', 'department store', 'discount chain', 'supermarket', 'shoppers', 'merchants', 'consumer prices', 'chain store', 'e-commerce', 'grocery', 'merchandise', 'apparel', 'consumer demand', 'shopping']
    money = ['percent', 'billion', 'million', 'dollars', 'sales', 'revenue', 'profit', 'shares', 'price', 'prices', 'spending', 'economy', 'economic', 'forecast', 'index', 'indices']
    rc = 0
    for w in retail:
        if w in t:
            rc += 1
    if rc == 0:
        return -1
    mc = 0
    for w in money:
        if w in t:
            mc += 1
    if rc >= 2 or (rc >= 1 and mc >= 1):
        return 2
    return -1

def lf_business_deal_capital(text):
    import re
    t = text.lower()
    if not re.search(r'\b(?:acquisition|acquisitions|acquire|acquires|acquired|merger|mergers|buyout|buy out|divest|divestiture|spin-off|spin off|initial public offering|ipo|agreed to buy|agreed to sell|deal worth|all-cash|all cash|joint venture|private equity|venture capital|shareholders?)\b', t):
        return -1
    if re.search(r'\b(?:company|companies|corp|corporation|inc|group|firm|ltd|co|business|billion|million|dollars|cash|shares|investors?|deal)\b', t):
        return 2
    return -1

def lf_business_market_move(text):
    import re
    t = text.lower()
    if not re.search(r'\d+(?:\.\d+)?\s*(?:percent|pct|%)', t):
        return -1
    verb = r'(?:rose|risen|fell|gained|dropped|declined|slid|slipped|climbed|surged|jumped|sank|advanced|retreated|tumbled|rallied)'
    if re.search(r'(?:shares|stock|stocks|index|indices|prices?|oil|euro|dollar|yen|markets?)\b[^.]{0,60}\b' + verb, t):
        return 2
    if re.search(verb + r'\s+(?:by\s+|about\s+|nearly\s+|more than\s+|as much as\s+|around\s+)\d+(?:\.\d+)?\s*(?:percent|pct|%)', t):
        return 2
    if re.search(r'(?:nyse|nasdaq|amex)\b', t) and re.search(r'\b(?:shares|stock|stocks|price|prices|closed|trading|deal)\b', t):
        return 2
    if re.search(r'\d+(?:\.\d+)?\s*(?:percent|pct)\s+(?:higher|lower)\b', t) and re.search(r'\b(?:shares|stock|stocks|sales|revenue|profit|prices?|index)\b', t):
        return 2
    return -1



def lf_sports_stats_pattern(text):
    import re
    t = text.lower()
    stats = re.search(r'\b\d{1,3}\s*(points?|rebounds?|assists?|yards?|runs?|hits?|goals?|strikeouts?|touchdowns?|wickets?|aces?|birdies?)\b', t)
    league = re.search(r'\b(nba|nfl|mlb|nhl|ncaa|pga|atp|wta|fifa|nascar|formula one)\b', t)
    sportword = re.search(r'\b(quarterback|pitcher|catcher|outfielder|rebounds?|assists?|touchdowns?|home runs?|innings?|wickets?|goals?|penalty|free throw|three-pointer|halftime|putt|birdie|eagle|match point|set point|welterweight|heavyweight|playoffs?|semifinal)\b', t)
    result = re.search(r'\b(scored|beats?|defeated|wins?|won|victory|loss|lost|leads?|tied|overtime|shootout|final)\b', t)
    if stats and (result or league or sportword):
        return 1
    if league and (result or sportword):
        return 1
    if sportword and result and re.search(r'\b(game|season|team|night|cup|league)\b', t):
        return 1
    return -1

def lf_biz_finance_lexicon(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(company|companies|corporation|corp|inc|ltd|chief executive|ceo|cfo|investors?|shareholders?|shares?|stocks?|profits?|revenues?|earnings|mergers?|acquisitions?|bankrupt\w*|dividends?|analysts?|nasdaq|dow jones|mortgages?|lenders?|insurance|airlines?|pharmaceutical\w*|unemployment|inflation)\b', t)
    weak = re.findall(r'\b(billion|million|percent|prices?|oil|energy|banks?|markets?|business\w*|industry|industries|deals?|firms?|group|board|manufactur\w*|factory|factories|trade|contracts?|customers?|consumers?|drugs?|sales)\b', t)
    if not strong and not weak:
        return -1
    guard = re.findall(r'\b(scored|points|team|league|cup|coach|game|touchdown|microsoft|windows|software|web|online|space|researchers|killed|troops|militants|bomb|explosion|government|minister|election)\b', t)
    if len(guard) >= 2:
        return -1
    score = 2 * len(strong) + len(weak) - 2 * len(guard)
    if len(strong) >= 2 and score >= 4:
        return 2
    if len(strong) >= 1 and len(weak) >= 2 and score >= 5:
        return 2
    return -1

def lf_tech_web_services(text):
    import re
    t = text.lower()
    terms = re.findall(r'\b(spam|e-?mail|website|web site|web-based|browsers?|blogs?|domains?|broadband|wireless|search engines?|downloads?|malware|spyware|viruses?|hackers?|servers?|msn|aol|yahoo|google|ebay|microsoft|windows|online|web|users)\b', t)
    if len(terms) < 2:
        return -1
    guard = re.search(r'\b(oil|crude|opec|stocks?|shares?|chief executive|bankrupt\w*|killed|troops|militants|bomb|explosion|election|minister|scored|touchdown|rebounds|league|coach)\b', t)
    if guard:
        return -1
    return 3

def lf_biz_market_commodity(text):
    import re
    t = text.lower()
    commodity = re.search(r'\b(oil|crude|opec|gasoline|heating oil|natural gas|barrels?|brent|futures|stocks?|shares?|dow jones|nasdaq|s&p|wall street|treasury|bonds?|dollar|yen|euro)\b', t)
    if not commodity:
        return -1
    move = re.search(r'\b(slid|slide|fell|fall|rose|rise|climb\w*|drop\w*|gain\w*|higher|lower|surge\w*|plunge\w*|prices?|trad\w*|settle\w*|rall\w*|declin\w*|slump\w*)\b', t)
    if not move:
        return -1
    guard = re.search(r'\b(scored|game|team|league|cup|coach|touchdown|points|microsoft|windows|software|space|researchers|killed|troops|militants|bomb|explosion|election|minister)\b', t)
    if guard:
        return -1
    return 2



def lf_sports_team_context(text):
    t = text.lower()
    terms = ["game", "team", "season", "night", "cup", "league", "win", "victory", "football", "basketball", "baseball", "hockey", "soccer", "coach", "champion", "player", "match", "tournament", "playoffs", "score", "scores", "defeated", "beat", "roster", "squad", "athlete", "inning", "touchdown", "goal", "goals", "pitcher", "quarterback"]
    strong = ["coach", "touchdown", "quarterback", "home run", "playoffs", "tournament", "league", "match", "roster", "squad", "pitcher"]
    c = sum(1 for w in terms if w in t)
    s = sum(1 for w in strong if w in t)
    if c >= 2:
        return 1
    if c >= 1 and s >= 1:
        return 1
    return -1

def lf_world_casualty_diplomacy(text):
    t = text.lower()
    casualty = ["killed", "killing", "wounded", "died", "death toll", "explosion", "blast", "attack", "bomb", "shooting", "clashes", "rescuers", "insurgents", "militants", "troops", "soldiers", "violence", "massacre", "casualties", "fatalities"]
    official = ["government", "minister", "president", "official", "officials", "police", "military", "forces", "security", "leader", "authorities", "parliament", "court", "election", "foreign", "rescuers", "agency"]
    dipl = ["foreign minister", "foreign ministry", "diplomatic", "summit", "treaty", "united nations", "peace talks", "human rights court", "envoy", "ambassador", "bilateral", "multilateral"]
    c = sum(1 for w in casualty if w in t)
    g = sum(1 for w in official if w in t)
    d = sum(1 for w in dipl if w in t)
    if c >= 2:
        return 0
    if c >= 1 and g >= 1:
        return 0
    if d >= 2:
        return 0
    if d >= 1 and g >= 1:
        return 0
    return -1

def lf_business_macro_survey(text):
    t = text.lower()
    strong = ["economy", "economic", "inflation", "unemployment", "central bank", "gdp", "consumer confidence", "capital spending", "market research", "retail sales", "manufacturing", "fiscal", "deficit", "payrolls", "trade deficit", "interest rate", "interest rates", "job growth"]
    weak = ["percent", "billion", "sales", "survey", "executive", "executives", "growth", "revenue", "profit", "profits", "quarterly", "forecast", "tariffs", "wages"]
    context = ["company", "corp", "firm", "market", "stock", "investor", "analyst", "earnings", "quarter", "ceo", "chief executive", "business", "retail", "restaurants", "industry"]
    s = sum(1 for w in strong if w in t)
    wcnt = sum(1 for w in weak if w in t)
    c = sum(1 for w in context if w in t)
    if s >= 2:
        return 2
    if s >= 1 and (wcnt >= 1 or c >= 1):
        return 2
    if wcnt >= 2 and c >= 1:
        return 2
    return -1

def lf_tech_science_digital(text):
    t = text.lower()
    sci = ["researchers", "scientists", "genetic", "gene", "dna", "biotech", "robotics", "robot", "satellite", "space agency", "space station", "space exploration", "astronomy", "physics", "chemistry", "biology", "clinical trial", "stem cell", "vaccine", "bacteria", "semiconductor", "chip"]
    digital = ["online", "web", "broadband", "wireless", "digital", "mobile phone", "handset", "gadget", "console", "video game", "blog", "spam", "trojan", "download", "telecom", "network", "video", "music", "technology", "microsoft", "ibm", "sony", "pc"]
    s = sum(1 for w in sci if w in t)
    d = sum(1 for w in digital if w in t)
    if s >= 1:
        return 3
    if d >= 2:
        return 3
    return -1

def lf_business_trade_policy(text):
    t = text.lower()
    strong = ["world trade organization", "wto", "trade sanctions", "anti-dumping", "trade dispute", "trade talks", "trade deal", "trade barrier", "trade barriers", "trade representative", "free trade", "protectionism"]
    trade = ["import", "imports", "export", "exports", "dumping", "tariff", "tariffs", "subsidies", "customs", "quota", "quotas", "trade policy"]
    commodity = ["oil", "crude", "opec", "energy", "steel", "aluminum", "agriculture", "farm", "gas", "petroleum", "fuel", "copper", "gold", "mining", "commodity", "commodities"]
    s = sum(1 for w in strong if w in t)
    tr = sum(1 for w in trade if w in t)
    co = sum(1 for w in commodity if w in t)
    if s >= 1:
        return 2
    if tr >= 2:
        return 2
    if tr >= 1 and co >= 1:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_tech_gadgets_formats, lf_sports_personnel, lf_business_retail_consumer, lf_business_deal_capital, lf_business_market_move, lf_sports_stats_pattern, lf_biz_finance_lexicon, lf_tech_web_services, lf_biz_market_commodity, lf_sports_team_context, lf_world_casualty_diplomacy, lf_business_macro_survey, lf_tech_science_digital, lf_business_trade_policy]
