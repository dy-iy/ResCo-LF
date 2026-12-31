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
    strong = [r'\bacquisition\b', r'\bmerger\b', r'\bbuyout\b', r'\btakeover\b', r'\bdividend\b', r'\bipo\b', r'\bquarterly\b', r'\bboard of directors\b', r'\bchief executive\b']
    terms = strong + [r'\bshares?\b', r'\bprofits?\b', r'\brevenues?\b', r'\bearnings\b', r'\bsales\b', r'\bstake\b', r'\banalysts?\b', r'\bshareholders?\b']
    s = sum(1 for p in strong if re.search(p, t))
    n = sum(1 for p in terms if re.search(p, t))
    if re.search(r'\b(?:processor|microchip|semiconductor|spaceship|docking|cosmodrome|astronaut)\b', t) and s < 2:
        return -1
    if s >= 1 or n >= 3:
        return 2
    return -1



def lf_sports_game_recap(text):
    import re
    t = text.lower()
    if re.search(r'\b\d+ points\b', t) and re.search(r'\b(victory|overtime|season opener|win|beat|defeated|scored)\b', t):
        return 1
    if re.search(r'\b(victory|overtime|season opener|touchdown|home run|3-pointer|three-pointer|free throw|game-tying)\b', t) and re.search(r'\b(team|coach|game|scored|points|league|season)\b', t):
        return 1
    if re.search(r'\bscored\b', t) and re.search(r'\bpoints\b', t):
        return 1
    if re.search(r'\b(coach|manager|quarterback|pitcher|roster|free agent|hired|signed)\b', t) and re.search(r'\b(team|coach|season|league|baseball|basketball|football|mets|yankees|sox)\b', t):
        return 1
    return -1

def lf_tech_product_internet(text):
    import re
    t = text.lower()
    tech = ['microsoft', 'linux', 'open-source', 'open source', 'web browser', 'browser', 'website', 'online', 'broadband', 'wireless', 'video game', 'handheld', 'console', 'nintendo', 'xbox', 'playstation', 'dvd', 'digital', 'chip', 'processor', 'gadget', 'download', 'application', 'server', 'dot-com', 'e-commerce', 'search engine', 'operating system', 'windows', 'mobile phone', 'cell phone', 'camera', 'robot', 'satellite', 'genome', 'vaccine', 'biotech', 'nanotech', 'spacecraft', 'astronaut']
    hits = sum(1 for w in tech if w in t)
    if hits >= 2:
        return 3
    if re.search(r'\b(microsoft|linux|nintendo|xbox|playstation|firefox|google|yahoo|broadband|wireless|operating system)\b', t):
        return 3
    if re.search(r'\b(web|technology|video|mobile|phones|users|version|space|digital)\b', t) and re.search(r'\b(new|launch|release|announce|service|product|device|network|screen|download)\b', t):
        return 3
    return -1

def lf_world_disaster_conflict(text):
    import re
    t = text.lower()
    high = ['killed', 'killing', 'explosion', 'bomb', 'bombing', 'troops', 'military', 'rebels', 'insurgents', 'militants', 'refugees', 'human rights', 'foreign minister', 'defense minister', 'government forces', 'security forces', 'flood', 'floods', 'typhoon', 'earthquake', 'landslide', 'disaster', 'evacuated', 'casualties', 'death toll', 'peace talks', 'united nations']
    if sum(1 for w in high if w in t) >= 2:
        return 0
    if re.search(r'\b(killed|killing|explosion|insurgents|militants|troops|typhoon|earthquake|landslide|refugees)\b', t) and re.search(r'\b(officials?|police|said|people|government|military|security|forces|region|northern|southern|minister)\b', t):
        return 0
    return -1

def lf_biz_retail_consumer(text):
    import re
    t = text.lower()
    retail = ['retail', 'retailer', 'retailers', 'shopping', 'shoppers', 'consumer confidence', 'consumer spending', 'holiday season', 'thanksgiving', 'chain store', 'department store', 'wal-mart', 'discount', 'merchandise', 'same-store', 'gift', 'e-commerce', 'sales rose', 'sales fell']
    hits = sum(1 for w in retail if w in t)
    if hits >= 2:
        return 2
    if re.search(r'\b(retail|shoppers?|consumer confidence|holiday shopping)\b', t) and re.search(r'\b(sales|percent|billion|million|spending|season)\b', t):
        return 2
    return -1

def lf_biz_finance_distress(text):
    import re
    t = text.lower()
    high = ['bankruptcy', 'liquidation', 'bankrupt', 'insolvency', 'investors', 'shareholders', 'stock market', 'shares rose', 'shares fell', 'shares closed', 'stock rose', 'stock fell', 'chief executive', 'public offering', 'profit warning', 'credit rating', 'debt']
    fin = ['shares', 'stocks', 'investor', 'profit', 'revenue', 'billion', 'percent', 'earnings', 'acquisition', 'merger', 'buyout', 'deal', 'chief executive', 'company']
    if any(w in t for w in high) and (re.search(r'\b\d+\s*percent\b', t) or 'billion' in t or 'million' in t or 'shares' in t):
        return 2
    if sum(1 for w in fin if w in t) >= 3:
        return 2
    return -1



def lf_sports_league_context(text):
    import re
    t = text.lower()
    strong = [r'\bfootball\b', r'\bbaseball\b', r'\bbasketball\b', r'\bhockey\b', r'\btouchdown\b', r'\bquarterback\b', r'\bpitcher\b', r'\binnings?\b', r'\bwickets?\b', r'\brebounds?\b', r'\bdunk\b', r'\bgoalkeeper\b', r'\bstriker\b', r'\bplayoffs?\b', r'\btournament\b', r'\bsemifinals?\b', r'\bleague\b', r'\bcup\b', r'\bgrand prix\b', r'\bformula one\b', r'\bnba\b', r'\bnfl\b', r'\bmlb\b', r'\bnhl\b', r'\bpga\b', r'\batp\b', r'\bwta\b']
    general = [r'\bteam\b', r'\bteams\b', r'\bgame\b', r'\bgames\b', r'\bseason\b', r'\bwin\b', r'\bwon\b', r'\bwins\b', r'\bvictory\b', r'\bbeat\b', r'\bdefeat\b', r'\bscore\b', r'\bscored\b', r'\bpoints\b', r'\bgoal\b', r'\bgoals\b', r'\bplayer\b', r'\bplayers\b', r'\bfinals?\b', r'\bround\b', r'\bchampions?\b', r'\bmedals?\b']
    s_hits = 0
    for p in strong:
        if re.search(p, t):
            s_hits += 1
    g_hits = 0
    for p in general:
        if re.search(p, t):
            g_hits += 1
    if s_hits >= 1 and g_hits >= 2:
        return 1
    if g_hits >= 3 and not re.search(r'\b(stocks?|shares?|percent|billion|profit|revenue|markets?|company|companies)\b', t):
        return 1
    return -1

def lf_tech_digital_media_context(text):
    import re
    t = text.lower()
    if '&lt;strong&gt;' in t or '<strong>' in t:
        return 3
    biz = re.search(r'\b(stocks?|shares?|profit|revenue|bankruptcy|merger|acquisition|earnings|sales)\b', t)
    hard_tech = re.search(r'\b(dvd|hd dvd|blu-ray|blu ray|spam|satellites?|spacecraft|encryption|virus|hackers?|robots?|semiconductor|genome|genetic|nanotechnology)\b', t)
    if biz and not hard_tech:
        return -1
    strong = [r'\bdvd\b', r'\bhd dvd\b', r'\bblu-ray\b', r'\bblu ray\b', r'\bvideo games?\b', r'\bdigital\b', r'\bspam\b', r'\bspacecraft\b', r'\bsatellites?\b', r'\bspace\b', r'\bweb\b', r'\bwebsite\b', r'\bonline\b', r'\bwireless\b', r'\bbroadband\b', r'\bencryption\b', r'\bvirus\b', r'\bhackers?\b', r'\brobots?\b', r'\bsemiconductor\b', r'\bchips?\b', r'\bnanotechnology\b', r'\bgenome\b', r'\bgenetic\b', r'\bresearchers?\b', r'\btechnology\b', r'\btechnologies\b', r'\bgadgets?\b', r'\bdevices?\b']
    context = [r'\bservices?\b', r'\bstudios?\b', r'\bmusic\b', r'\bvideos?\b', r'\bdownloads?\b', r'\busers?\b', r'\bdata\b', r'\bnetworks?\b', r'\bsecurity\b', r'\bsystems?\b', r'\bresearch\b', r'\bscientists?\b', r'\bcompanies\b', r'\bcompany\b', r'\bproducts?\b', r'\blaunch(?:ed)?\b', r'\bstandards?\b', r'\bformat\b', r'\bdevelop(?:ed|ment)?\b', r'\btests?\b', r'\btrials?\b', r'\bmobile\b', r'\bphones?\b', r'\bcameras?\b', r'\btelevision\b', r'\btv\b', r'\bfilms?\b', r'\bmovies?\b', r'\bspace\b', r'\bvideo\b']
    s_hits = 0
    for p in strong:
        if re.search(p, t):
            s_hits += 1
    c_hits = 0
    for p in context:
        if re.search(p, t):
            c_hits += 1
    if s_hits >= 1 and c_hits >= 2:
        return 3
    if s_hits >= 2:
        return 3
    return -1

def lf_biz_money_signal_guard(text):
    import re
    t = text.lower()
    money = re.search(r'(\$\s?\d[\d,.]*\s*(?:billion|million|bn|mln)?|\b\d+(?:\.\d+)?\s*(?:percent|billion|million|bn|mln)\b)', t)
    if not money:
        return -1
    biz = re.search(r'\b(company|companies|corp|corporation|inc|firm|bank|oil|prices?|sales|markets?|economy|stocks?|shares?|profit|revenue|executive|industry|business|investors?|financial|inflation|bankruptcy|merger|acquisition)\b', t)
    if not biz:
        return -1
    sports = re.search(r'\b(team|teams|game|games|season|league|quarterback|touchdown|playoffs?|match|cup|tournament|champions|nfl|nba|mlb|nhl|player|players)\b', t)
    if sports and not re.search(r'\b(stocks?|shares?|profit|revenue|bankruptcy|merger|acquisition|prices?|sales|economy|inflation)\b', t):
        return -1
    return 2

def lf_biz_market_flow(text):
    import re
    t = text.lower()
    core = re.search(r'\b(stocks?|shares?|markets?|trading|investors?|dow|nasdaq|bonds?|yields?|currenc(?:y|ies)|crude|oil|economy|inflation|bankruptcy)\b', t)
    if not core:
        return -1
    terms = [r'\bstocks?\b', r'\bshares?\b', r'\bmarkets?\b', r'\btrading\b', r'\binvestors?\b', r'\bdow\b', r'\bnasdaq\b', r'\bbonds?\b', r'\byields?\b', r'\bcurrenc(?:y|ies)\b', r'\boil\b', r'\bcrude\b', r'\bprices?\b', r'\bfell\b', r'\brose\b', r'\bgains?\b', r'\bloss(?:es)?\b', r'\bpercent\b', r'\bpoints?\b', r'\bsales\b', r'\brevenue\b', r'\bprofit\b', r'\bbillion\b', r'\bmillion\b']
    hits = 0
    for p in terms:
        if re.search(p, t):
            hits += 1
    if hits >= 3:
        return 2
    return -1

def lf_biz_corp_finance_context(text):
    import re
    t = text.lower()
    corp = re.search(r'\b(company|companies|corp|corporation|inc|ltd|firm|group|business|unit|executive|ceo|chairman|bank|insurer|airline|manufacturer|producer)\b', t)
    if not corp:
        return -1
    money_terms = [r'\bbillion\b', r'\bmillion\b', r'\bprofit\b', r'\brevenue\b', r'\bearnings\b', r'\bsales\b', r'\bshares?\b', r'\bstocks?\b', r'\bbankruptcy\b', r'\bdebt\b', r'\bloans?\b', r'\bcredit\b', r'\binvest(?:ment|ments|ed|ing)?\b', r'\bacquisition\b', r'\bmerger\b', r'\bdeal\b', r'\bcontract\b', r'\bbuy\b', r'\bsell\b', r'\bsale\b', r'\bprices?\b', r'\bpercent\b']
    hits = 0
    for p in money_terms:
        if re.search(p, t):
            hits += 1
    if hits >= 2:
        return 2
    return -1



def lf_sports_offfield_discipline(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(suspend(?:ed|ing|s)?|suspension|brawl|fined|ejected|expelled|banned|injured reserve|injured list|injury|injured|free agent|trade deadline|drafted|roster)\b', t)
    weak = re.findall(r'\b(players?|teams?|game|games|season|league|match|club|franchise|manager|fans|stadium|arena|tournament|playoffs?|postseason|nba|nfl|mlb|nhl)\b', t)
    if len(strong) >= 2 or (strong and weak):
        return 1
    return -1

def lf_world_diplomacy_institutions(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(united nations|u\.n\.?|un workers?|un officials?|diplomats?|embassy|foreign ministry|foreign minister|peace talks?|ceasefire|treaty|opposition (?:leader|spokesman|party)|house arrest|ruling party|government officials?|security forces|militants?|insurgents?|military leader|political prisoner|human rights)\b', t)
    weak = re.findall(r'\b(government|officials?|minister|party|leader|police|military|president|spokesman|country|nation|reuters|afp|ap|said|authorities)\b', t)
    if len(strong) >= 2 or (strong and weak):
        return 0
    return -1

def lf_biz_trade_regulation(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(wto|world trade organization|trade sanctions|antidumping|antitrust|fda|food and drug administration|drug approval|regulatory approval|tariffs?|customs duties|trade dispute|export subsidies)\b', t)
    weak = re.findall(r'\b(company|companies|corporate|industry|market|prices?|drug|pharmaceutical|imports?|exports?|shipments?|ruling|regulation|regulators?|lawsuit|settlement|court)\b', t)
    if len(strong) >= 2 or (strong and weak):
        return 2
    return -1

def lf_biz_labor_restructuring(text):
    import re
    t = text.lower()
    strong = re.findall(r'\b(layoffs?|lay off|laid off|job cuts?|cutting jobs|cut \d[\d,]* (?:to \d[\d,]* )?jobs?|restructuring|bankruptcy protection|plant closing|severance|cost-cutting|cost cuts|pension plan)\b', t)
    weak = re.findall(r'\b(airlines?|airways|employees?|workers?|workforce|union|company|companies|corp|corporation|jobs?|positions|costs?|operations)\b', t)
    if strong and weak:
        return 2
    if len(strong) >= 2:
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_game_recap, lf_tech_product_internet, lf_world_disaster_conflict, lf_biz_retail_consumer, lf_biz_finance_distress, lf_sports_league_context, lf_tech_digital_media_context, lf_biz_money_signal_guard, lf_biz_market_flow, lf_biz_corp_finance_context, lf_sports_offfield_discipline, lf_world_diplomacy_institutions, lf_biz_trade_regulation, lf_biz_labor_restructuring]
