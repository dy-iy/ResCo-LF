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
    t = text.lower()
    terms = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'acquisition', 'merger', 'buyout', 'stake', 'quarterly', 'dividend', 'analyst', 'nasdaq', 'nyse', 'ipo', 'chief executive', 'board of directors', 'takeover']
    strong = ['acquisition', 'merger', 'buyout', 'takeover', 'stake', 'dividend', 'nasdaq', 'nyse', 'ipo', 'quarterly']
    n = 0
    s = 0
    for w in terms:
        if w in t:
            n += 1
    for w in strong:
        if w in t:
            s += 1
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

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_tech_gadgets_formats, lf_sports_personnel, lf_business_retail_consumer, lf_business_deal_capital, lf_business_market_move]
