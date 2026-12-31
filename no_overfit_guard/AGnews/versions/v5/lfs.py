"""AGnews 冷启动文本规则；不读取任何金标或已有弱标签，未命中时弃权。"""

ABSTAIN = -1


def lf_world_politics(text):
    import re
    text = text.lower()
    if not re.search(r'\b(?:president|prime minister|parliament|elections?|diplomats?|united nations)\b', text):
        return ABSTAIN
    if re.search(r'\b(?:chief executive|ceo|cfo|chairman|corp|inc|compan(?:y|ies)|shares?|stocks?|earnings|profits?|revenues?|quarterly|deficit|tax breaks|free trade|trade agreement|media|broadcast\w*|radio|television|basketball|football|baseball|coach|general manager|contract)\b', text):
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




def lf_sports_lex_balance(text):
    import re
    t = text.lower()
    strong = ('coach', 'touchdown', 'quarterback', 'goalkeeper', 'striker', 'innings', 'wicket', 'batsman', 'bowler', 'cricket', 'test match', 'one-day international', 'playoff', 'playoffs', 'halftime', 'free throw', 'penalty kick', 'grand slam', 'nba', 'nfl', 'mlb', 'nhl', 'world series', 'world cup', 'stanley cup', 'super bowl', 'premier league')
    mid = ('team', 'league', 'cup', 'scored', 'points', 'victory', 'win', 'wins', 'won', 'season', 'football', 'soccer', 'baseball', 'hockey', 'tennis', 'golf', 'boxing', 'tournament', 'match', 'game', 'games', 'player', 'players', 'referee', 'stadium', 'semifinal', 'final', 'series')
    strong_hits = 0
    for w in strong:
        if w in t:
            strong_hits += 1
    mid_hits = 0
    for w in mid:
        if w in t:
            mid_hits += 1
    if ('video game' in t or 'console' in t or 'website' in t or 'web site' in t) and strong_hits == 0:
        return -1
    if strong_hits >= 1 and (mid_hits >= 1 or strong_hits >= 2):
        return 1
    if mid_hits >= 3 and ('game' in t or 'match' in t or 'team' in t) and ('scored' in t or 'points' in t or 'victory' in t or 'won' in t or 'win' in t):
        return 1
    return -1

def lf_tech_gadgets_lex(text):
    import re
    t = text.lower()
    gadget = ('video game', 'video-game', 'handheld', 'game console', 'playstation', 'xbox', 'nintendo', 'game boy', 'ipod', 'mp3 player', 'digital camera', 'mobile phone', 'cell phone', 'cellphone', 'smartphone', 'pda', 'blackberry', 'ringtone', 'broadband', 'wi-fi', 'wifi', 'bluetooth', 'dvd', 'high-definition', 'flat-panel', 'lcd', 'microprocessor', 'semiconductor', 'operating system', 'browser', 'search engine', 'instant messaging', 'website', 'web site', 'online service', 'download', 'spam', 'open source')
    g_hits = 0
    for w in gadget:
        if w in t:
            g_hits += 1
    if g_hits >= 1:
        biz = ('stocks', 'shares', 'investors', 'dividend', 'earnings', 'nasdaq', 'dow jones')
        biz_hits = 0
        for w in biz:
            if w in t:
                biz_hits += 1
        if biz_hits >= 1 and g_hits == 1:
            if not ('video game' in t or 'console' in t or 'handheld' in t or 'nintendo' in t or 'ipod' in t or 'cell phone' in t or 'mobile phone' in t):
                return -1
        return 3
    web_terms = ('web', 'online', 'users', 'version', 'mobile', 'phones', 'video', 'music', 'space', 'technology', 'wireless')
    w_hits = 0
    for w in web_terms:
        if w in t:
            w_hits += 1
    firms = ('microsoft', 'google', 'yahoo', 'aol', 'intel', 'apple', 'sony', 'samsung', 'motorola')
    firm_hit = 0
    for f in firms:
        if f in t:
            firm_hit = 1
    if firm_hit == 1 and w_hits >= 2:
        return 3
    if w_hits >= 3 and ('web' in t or 'online' in t or 'users' in t or 'version' in t):
        return 3
    return -1

def lf_biz_market_lex(text):
    import re
    t = text.lower()
    strong = ('stocks', 'shares', 'investors', 'investor', 'dow jones', 'nasdaq', 's&p', 'wall street', 'bond yields', 'treasury', 'bonds', 'crude oil', 'oil prices', 'opec', 'dollar', 'euro', 'yen', 'currency', 'dividend', 'earnings', 'revenue', 'profit', 'buyout', 'acquisition', 'takeover', 'initial public offering', 'market capitalization', 'per share', 'stock market', 'shareholders', 'quarterly')
    mid = ('prices', 'trading', 'percent', 'billion', 'million', 'market', 'analysts', 'sales', 'deal', 'stake', 'bid', 'cash', 'quarter', 'fiscal', 'economy', 'economic')
    strong_hits = 0
    for w in strong:
        if w in t:
            strong_hits += 1
    mid_hits = 0
    for w in mid:
        if w in t:
            mid_hits += 1
    if ('oil' in t) and ('prices' in t or 'crude' in t or 'opec' in t):
        strong_hits += 1
    if ('coach' in t or 'scored' in t or 'touchdown' in t or 'quarterback' in t) and strong_hits < 2:
        return -1
    if strong_hits >= 2 and mid_hits >= 1:
        return 2
    if strong_hits >= 3:
        return 2
    if strong_hits == 1 and mid_hits >= 3:
        return 2
    if strong_hits == 1 and mid_hits >= 2 and ('percent' in t or 'billion' in t or 'million' in t or 'prices' in t):
        return 2
    return -1

def lf_biz_stock_move(text):
    import re
    t = text.lower()
    if re.search(r'\b(shares|stock)\b[^.]{0,80}\b(rose|fell|gained|dropped|climbed|slipped|declined|advanced|surged|tumbled|jumped|slumped)\b', t):
        return 2
    if re.search(r'\b(rose|fell|gained|dropped|climbed|slipped|declined|advanced|surged|tumbled|jumped|slumped)\b[^.]{0,60}\b(shares|stock)\b', t):
        return 2
    if 's&p 500' in t or 'nasdaq composite' in t or 'dow jones' in t or 'nyse' in t or 'nasdaq' in t:
        if 'index' in t or 'composite' in t or 'average' in t or 'stock' in t or 'shares' in t or 'closed' in t or 'rose' in t or 'fell' in t:
            return 2
    if re.search(r'52-week (high|low)', t) and ('share' in t or 'stock' in t):
        return 2
    if re.search(r'traded at \$?\d', t):
        return 2
    return -1



def lf_sports_score_game(text):
    import re
    t = text.lower()
    if not re.search(r"\b\d{1,3}-\d{1,3}\b", t):
        return -1
    cues = ("points", "rebounds", "assists", "touchdown", "yards", "goals", "scored", "win over", "beat", "victory", "lead", "quarter", "inning", "period", "season", "team", "game", "night", "ap -", "league", "cup")
    hits = sum(1 for w in cues if w in t)
    if hits >= 2:
        return 1
    return -1

def lf_world_intl_report(text):
    t = text.lower()
    world = ("government officials", "security official", "foreign ministry", "foreign minister", "prime minister", "troops", "military", "killed", "killing", "attack", "bomb", "insurgent", "iraq", "baghdad", "afghanistan", "iran", "nuclear", "peace", "israel", "palestinian", "gaza", "parliament", "election", "summit", "sanctions", "rebel", "cabinet", "president", "casualties", "wounded", "militia", "border")
    biz = ("shares", "stocks", "nasdaq", "profit", "revenue", "percent", "billion", "corp", "retail", "sales")
    sport = ("rebounds", "touchdown", "inning", "playoffs", "quarterback", "points")
    wh = sum(1 for w in world if w in t)
    if wh < 2:
        return -1
    if sum(1 for b in biz if b in t) >= 2:
        return -1
    if sum(1 for s in sport if s in t) >= 2:
        return -1
    if wh >= 3:
        return 0
    if "said" in t or "reuters" in t or "ap -" in t:
        return 0
    return -1

def lf_biz_corp_deal(text):
    t = text.lower()
    strong = ("up for sale", "buyout", "takeover", "merger", "shareholders", "tender", "initial public offering", "chief executive", "chief financial officer", "board of directors", "proxy", "plans to retire", "stepping down", "resigned as", "stake in", "bid for", "buy its", "sell its")
    corp = ("corp", " inc", "company", "co.", "ltd", "holdings", "shares", "stock", "billion", "million", "firm")
    sport = ("rebounds", "touchdown", "inning", "quarterback", "playoffs")
    sh = sum(1 for w in strong if w in t)
    if sh == 0:
        return -1
    if any(s in t for s in sport):
        return -1
    ch = sum(1 for c in corp if c in t)
    if sh >= 2 or (sh >= 1 and ch >= 1):
        return 2
    return -1

def lf_tech_telecom_platform(text):
    t = text.lower()
    strong = ("microsoft", "windows", "linux", "browser", "operating system", "semiconductor", "broadband", "telecom", "telco", "handset", "server", "encryption", "domain name", "website", "web site", "search engine", "microprocessor", "spam", "virus", "wireless")
    weak = ("chip", "digital", "platform", "version", "users", "web", "device", "online", "network", "technology", "mobile", "gadget")
    sport = ("rebounds", "touchdown", "inning", "quarterback", "playoffs")
    sh = sum(1 for w in strong if w in t)
    wh = sum(1 for w in weak if w in t)
    if sh == 0:
        return -1
    if any(s in t for s in sport):
        return -1
    if sh >= 2 or (sh >= 1 and wh >= 1):
        return 3
    return -1

def lf_biz_retail_holiday(text):
    t = text.lower()
    retail = ("holiday shopping", "shopping season", "shoppers", "retailer", "retail chain", "retail sales", "same-store sales", "consumer spending", "department store", "discount chain", "chain stores", "merchant", "apparel", "toy store", "wal-mart", "electronics chain", "store traffic", "gift card")
    rh = sum(1 for w in retail if w in t)
    if rh >= 2:
        return 2
    if rh >= 1 and ("percent" in t or "sales" in t or "billion" in t) and ("retail" in t or "shoppers" in t or "shopping" in t or "stores" in t):
        return 2
    return -1



def lf_biz_lex_net(text):
    import re
    t = text.lower()
    biz = re.findall(r'\b(company|corp|inc|bank|banks|market|markets|investors|shares|revenue|profit|profits|sales|billion|million|percent|dollar|dollars|economy|economic|financial|earnings|debt|executive|industry|retail|trade|consumer|consumers|prices|rates|oil|energy|airline|manufacturing|jobs|unemployment|inflation|gdp|merger|stake|securities|insurance)\b', t)
    sports = re.findall(r'\b(game|team|coach|season|cup|league|player|players|goal|match|tournament|championship|football|baseball|basketball|hockey|tennis|win|won|scored)\b', t)
    world = re.findall(r'\b(government|officials|police|military|troops|killed|dead|minister|president|palestinian|arafat|nuclear|war|attack|rescue)\b', t)
    tech = re.findall(r'\b(technology|researchers|research|space|web|online|microsoft|ibm|pc|music|copyright|piracy|network|service)\b', t)
    b = len(biz)
    if b >= 2 and b - len(sports) - len(world) - len(tech) >= 2:
        return 2
    return -1

def lf_world_casualty_official(text):
    import re
    t = text.lower()
    if re.search(r'\b(killed|dead|death toll|died|missing|injured|wounded|casualties|rescue|rescuers)\b', t) and re.search(r'\b(officials?|government|police|minister|agency|authorities|military|army|troops|reported)\b', t):
        return 0
    return -1

def lf_tech_copyright_file(text):
    import re
    t = text.lower()
    if re.search(r'\b(copyright|piracy|file[- ]?sharing|peer[- ]to[- ]peer|p2p)\b', t):
        return 3
    if re.search(r'\b(download|downloads|downloading)\b', t) and re.search(r'\b(record|recording|music)\b', t):
        return 3
    return -1

def lf_biz_fin_distress(text):
    import re
    t = text.lower()
    if re.search(r'\b(bankruptcy|chapter 11|liquidation|creditors|insolvency|debt restructuring|reorganization|receivership|default|layoffs|job cuts|write[- ]?down)\b', t):
        return 2
    return -1

def lf_biz_macro_indicator(text):
    import re
    t = text.lower()
    if re.search(r'\b(inflation|interest rates?|central bank|unemployment|gdp|trade deficit|consumer confidence|retail sales|housing starts|mortgage rates?|federal reserve|monetary policy|economic growth|jobless)\b', t):
        return 2
    return -1



def lf_sports_team_season_lex(text):
    import re
    t = text.lower()
    strong = ['team', 'season', 'coach', 'player', 'league', 'cup', 'champions', 'playoff', 'tournament', 'match', 'game', 'football', 'basketball', 'baseball', 'hockey', 'soccer', 'tennis', 'golf', 'cricket', 'pitcher', 'runner', 'defender', 'striker', 'goalkeeper', 'fans', 'stadium', 'field', 'court', 'pitch', 'inning', 'wicket', 'goal', 'touchdown', 'rebound', 'contract', 'injured', 'suspended']
    neg = ['stock', 'shares', 'profit', 'revenue', 'company', 'market', 'dollar', 'fund', 'earnings', 'government', 'minister', 'president', 'election', 'troops', 'military', 'nuclear', 'web', 'online', 'users', 'technology', 'space', 'server', 'email', 'spam']
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    n = sum(1 for w in neg if re.search(r'\b' + w + r'\b', t))
    if s >= 2 and n <= 1:
        return 1
    if s >= 1 and re.search(r'\b(team|season|coach|player|league|cup|champions|playoff|tournament|football|basketball|baseball|hockey|soccer|tennis|golf|cricket|pitcher|runner|defender|striker|goalkeeper)\b', t) and n == 0:
        return 1
    return -1

def lf_tech_space_web_lex(text):
    import re
    t = text.lower()
    strong = ['space', 'orbit', 'satellite', 'planet', 'mars', 'astronomer', 'telescope', 'mission', 'probe', 'launch', 'microsoft', 'ibm', 'web', 'online', 'users', 'website', 'server', 'browser', 'email', 'spam', 'url', 'domain', 'network', 'wireless', 'chip', 'device', 'gadget', 'robot', 'music', 'video', 'pc', 'researchers', 'technology', 'digital', 'mobile', 'phone', 'camera', 'download', 'upload', 'privacy', 'security']
    neg = ['team', 'game', 'season', 'coach', 'player', 'league', 'cup', 'score', 'touchdown', 'stock', 'shares', 'profit', 'revenue', 'company', 'market', 'dollar', 'fund', 'earnings', 'government', 'minister', 'president', 'election', 'troops', 'military', 'nuclear']
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    n = sum(1 for w in neg if re.search(r'\b' + w + r'\b', t))
    if s >= 2 and n <= 1:
        return 3
    if s >= 1 and re.search(r'\b(space|orbit|satellite|planet|mars|astronomer|telescope|mission|probe|microsoft|ibm|website|server|browser|email|spam|url|domain|network|wireless|chip|device|gadget|robot|pc|researchers)\b', t) and n == 0:
        return 3
    return -1

def lf_world_geopol_lex(text):
    import re
    t = text.lower()
    strong = ['foreign minister', 'prime minister', 'defense minister', 'secretary of state', 'human rights', 'diplomatic', 'ceasefire', 'nuclear', 'palestinian', 'iraq', 'iran', 'israel', 'troops', 'military', 'insurgent', 'rebel', 'sanctions', 'embassy', 'summit', 'treaty', 'parliament', 'election', 'coalition', 'foreign ministry', 'international court']
    generic = ['government', 'president', 'minister', 'official', 'country', 'border', 'peace', 'attack', 'killed', 'violence', 'unrest', 'court', 'ruling', 'international', 'leader']
    neg = ['team', 'game', 'season', 'coach', 'player', 'league', 'cup', 'score', 'touchdown', 'stock', 'shares', 'profit', 'revenue', 'company', 'market', 'dollar', 'fund', 'earnings', 'web', 'online', 'users', 'technology', 'space']
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    g = sum(1 for w in generic if re.search(r'\b' + w + r'\b', t))
    n = sum(1 for w in neg if re.search(r'\b' + w + r'\b', t))
    if s >= 2 and n <= 1:
        return 0
    if s >= 1 and g >= 2 and n == 0:
        return 0
    return -1

def lf_world_agency_gov(text):
    import re
    t = text.lower()
    if not re.search(r'\b(ap|afp|reuters)\b', t):
        return -1
    if not re.search(r'\b(government|president|minister|official|leader|party|election|parliament|court|police|military|troops|border|foreign)\b', t):
        return -1
    if re.search(r'\b(team|game|season|coach|player|league|cup|score|stock|shares|profit|revenue|company|market|dollar|fund|earnings|web|online|users|technology|space)\b', t):
        return -1
    return 0

def lf_biz_corp_fin_lex(text):
    import re
    t = text.lower()
    strong = ['billion', 'million', 'profit', 'revenue', 'earnings', 'shares', 'stock', 'acquisition', 'acquire', 'merger', 'merge', 'buyout', 'stake', 'dividend', 'investor', 'investment', 'fund', 'dollar', 'sales', 'quarter', 'quarterly', 'ceo', 'chairman', 'board of directors', 'company', 'corp', 'firm', 'retailer', 'retail', 'consumer', 'oil', 'drug', 'holiday']
    neg = ['team', 'game', 'season', 'coach', 'player', 'league', 'cup', 'score', 'touchdown', 'government', 'minister', 'president', 'election', 'troops', 'military', 'nuclear', 'web', 'online', 'users', 'technology', 'space', 'server', 'email', 'spam']
    s = sum(1 for w in strong if re.search(r'\b' + w + r'\b', t))
    n = sum(1 for w in neg if re.search(r'\b' + w + r'\b', t))
    if s >= 2 and n <= 1:
        return 2
    if s >= 1 and re.search(r'\b(profit|revenue|earnings|shares|stock|acquisition|merger|buyout|sales|quarter|billion|million|dollar)\b', t) and n == 0:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_sports_lex_balance, lf_tech_gadgets_lex, lf_biz_market_lex, lf_biz_stock_move, lf_sports_score_game, lf_world_intl_report, lf_biz_corp_deal, lf_tech_telecom_platform, lf_biz_retail_holiday, lf_biz_lex_net, lf_world_casualty_official, lf_tech_copyright_file, lf_biz_fin_distress, lf_biz_macro_indicator, lf_sports_team_season_lex, lf_tech_space_web_lex, lf_world_geopol_lex, lf_world_agency_gov, lf_biz_corp_fin_lex]
