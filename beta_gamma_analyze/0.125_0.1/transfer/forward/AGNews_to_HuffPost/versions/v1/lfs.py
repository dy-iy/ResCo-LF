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
    strong = r'\b(?:acquisition|merger|buyout|takeover|dividend|nasdaq|nyse|ipo|quarterly|stake)\b'
    if re.search(strong, t) or re.search(r'\bboard of directors\b', t):
        return 2
    weak = ['shares', 'profit', 'revenue', 'earnings', 'sales', 'analyst', 'analysts', 'chief executive']
    n = 0
    for w in weak:
        if re.search(r'\b' + w + r'\b', t):
            n += 1
    if n >= 3:
        return 2
    return -1



def lf_sports_scoring_recap(text):
    import re
    t = text.lower()
    score = re.search(r'\b(scored|finished with|had|added|led|lead)\s+\d+\s+(points|goals|runs|rebounds|assists|hits|yards|wickets)\b', t)
    score2 = re.search(r'\b(game-tying|game-winning|buzzer-beater|3-pointer|three-pointer|touchdown|home run|field goal|free throw|overtime|season opener|victory over|defeated|beat \w+ \d+-\d+|\d+-\d+ victory)\b', t)
    context = re.search(r'\b(game|team|season|night|league|coach|player|victory|win|points|goal|match|cup)\b', t)
    if score or (score2 and context):
        return 1
    return -1

def lf_scitech_consumer_electronics(text):
    import re
    t = text.lower()
    device = re.search(r'\b(video game|video-game|console|handheld|dvd|hd dvd|blu-ray|optical disc|digital camera|mp3 player|cell phone|mobile phone|handset|ringtone|ring tones|broadband|wireless|semiconductor|microprocessor|chipset|gadget|electronics|plasma|lcd|high-definition|next-generation|download(able)? (music|video|game)s?)\b', t)
    context = re.search(r'\b(device|screen|player|phone|chip|digital|music|video|content|standard|users|service|technology|game|disc|format|maker|company|said)\b', t)
    if device and context:
        return 3
    return -1

def lf_business_retail_holiday(text):
    import re
    t = text.lower()
    retail = re.search(r'\b(retail(er|ers|ing)?|shoppers?|holiday shopping|shopping season|consumer confidence|thanksgiving|black friday|mall|store sales|same-store|gift card|e-commerce|online retail|department store|discount retailer)\b', t)
    market = re.search(r'\b(sales|percent|company|spending|prices|market|index|indices|billion|million|shares|economy|consumer|revenue|profit)\b', t)
    if retail and market:
        return 2
    return -1

def lf_business_corporate_distress(text):
    import re
    t = text.lower()
    distress = re.search(r'\b(bankruptcy|liquidat(e|ion|ing)|creditors?|bondholders?|insolven(cy|t)|default|restructur(e|ing)|debt|shares? (rose|fell|gained|dropped|closed|slipped)|stock (rose|fell|gained|dropped)|dividend|buyback|write-down|writeoff)\b', t)
    company = re.search(r'\b(company|corp|inc|ltd|group|shares|stock|percent|billion|million|investors?|chief executive|reuters)\b', t)
    if distress and company:
        return 2
    return -1

def lf_business_deals_ma(text):
    import re
    t = text.lower()
    deal = re.search(r'\b(acqui(re|red|sition)|merger|merge|buyout|buy out|agreed to buy|agreed to sell|deal worth|joint venture|strategic partnership|business combination|sell(s|ing)? .{0,30}(business|unit|division|company)|purchas(e|ed|ing) .{0,40}(company|business|unit|division|firm))\b', t)
    marker = re.search(r'\b(company|corp|inc|ltd|group|billion|million|shares|percent|investors?|chief executive|board|shareholders?)\b', t)
    tech_guard = re.search(r'\b(technology|technical|electronics|semiconductor|video game|web|digital|network|telecom)\b', t)
    if deal and marker and not tech_guard:
        return 2
    return -1



def lf_sports_team_league_news(text):
    import re
    t = text.lower()
    sport = re.search(r'\b(coach|head coach|league|season|game|games|roster|lineup|playoffs?|postseason|quarterback|pitcher|catcher|outfielder|defenseman|goalkeeper|midfielder|running back|wide receiver|point guard)\b', t)
    ctx = re.search(r'\b(fired|hired|signed|traded|suspended|injury|injured|roster|draft|playoff|playoffs|conference|division|contract|free agent|disabled list|injured reserve|head coach|starting lineup|general manager)\b', t)
    if sport and ctx:
        return 1
    return -1

def lf_scitech_telecom_security(text):
    import re
    t = text.lower()
    strong = re.search(r'\b(telecom|telecommunications|wireless|broadband|cellular|cell phone|mobile phone|smartphone|dsl|cable modem|fiber optic|router|routers|server|servers|database|encryption|firewall|malware|spyware|computer virus|virus outbreak|spam|phishing|browser|domain name|web site|website|web browser|operating system|linux|unix)\b', t)
    techctx = re.search(r'\b(network|networks|online|web|users|customers|data|security|service|services|provider|company|technology|systems)\b', t)
    if strong and techctx:
        return 3
    return -1

def lf_business_pharma_drug(text):
    import re
    t = text.lower()
    drug = re.search(r'\b(fda|drug|pharmaceutical|biotech|clinical trial|clinical trials|medicine|medication|prescription|therapy|treatment)\b', t)
    biz = re.search(r'\b(company|corp|inc|ltd|shares|stock|investors|market|sales|billion|million|revenue|earnings|application)\b', t)
    if drug and biz:
        return 2
    return -1

def lf_business_labor_employment(text):
    import re
    t = text.lower()
    emp = re.search(r'\b(jobs?|layoffs?|unemployment|payrolls?|workforce|hiring|fired|union|strike|wages?|salaries|benefits|pension|workers)\b', t)
    biz = re.search(r'\b(company|corp|inc|ltd|employers?|employees?|economy|economic|manufacturer|plant|factory|billion|million|percent|market|industry)\b', t)
    if emp and biz:
        return 2
    return -1



def lf_world_affairs_balance(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z]+", t))
    world = {'government','minister','foreign','diplomatic','diplomats','opposition','parliament','treaty','sanctions','rights','court','ruling','coalition','military','troops','forces','rebels','militants','insurgents','embassy','border','province','peace','ceasefire','envoy','summit','nations','council','leader','president','cabinet','arrested','detained','protest','protesters','police','killed','killing','died','dead','deaths','injured','wounded','missing','trapped','rescuers','rescue','explosion','blast','miners','miner','mine','accident','crash','flood','earthquake','storm','landslide','collapse','ferry','derail','bomb','bombing','stampede','attack','attacks','militant','hostage','hostages','soldiers','army','navy','airstrike','airport'}
    biz = {'shares','stocks','investors','company','companies','profit','revenue','sales','merger','acquisition','executive','economy','billion','dollars','market','markets','oil','crude','banks','business','deal','deals','chief','securities','nasdaq','prices'}
    sp = {'team','teams','coach','game','games','season','points','league','cup','football','basketball','baseball','win','wins','scored','goal','match','pitcher','touchdown','playoff','tournament','player','players','fans'}
    tech = {'microsoft','web','online','users','technology','phones','windows','version','video','music','digital','network','wireless','mobile','blog','blogs','device','devices','chip','chips','gadget','broadband','streaming','portal','browser'}
    w = len(words & world)
    b = len(words & biz)
    s = len(words & sp)
    te = len(words & tech)
    if w >= 2 and w > b and w > s and w > te:
        return 0
    return -1

def lf_business_market_balance(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z]+", t))
    biz = {'shares','stocks','investors','investor','securities','analysts','traders','trading','profit','profits','revenue','revenues','sales','merger','acquisitions','corporate','corporation','company','companies','executive','economy','economic','billion','dollars','bonds','markets','market','nasdaq','dow','prices','oil','crude','banks','bank','firms','business','deals','dividend','buyout','quarter','forecast','outlook','corp'}
    sp = {'team','teams','coach','game','games','season','points','league','cup','football','basketball','baseball','win','wins','scored','goal','goals','match','innings','pitcher','touchdown','playoff','playoffs','tournament','player','players','fans'}
    tech = {'microsoft','yahoo','google','aol','msn','amazon','ebay','web','online','users','technology','phones','windows','version','video','music','digital','network','wireless','mobile','blog','blogs','device','devices','chip','chips','gadget','broadband','streaming','portal','browser'}
    world = {'government','minister','military','forces','troops','rebels','militants','baghdad','iraq','afghanistan','parliament','coalition','ceasefire','killed','police','officials','opposition','embassy','border','province'}
    b = len(words & biz)
    if re.search(r'\bchief executive\b', t):
        b += 1
    s = len(words & sp)
    te = len(words & tech)
    w = len(words & world)
    if b >= 2 and b > s and b > te and b > w:
        return 2
    return -1

def lf_scitech_web_services(text):
    import re
    t = text.lower()
    words = set(re.findall(r"[a-z]+", t))
    core = {'microsoft','yahoo','google','aol','msn','amazon','ebay','web','online','users','user','windows','phones','phone','version','video','music','technology','space','service','services','blog','blogs','broadband','wireless','mobile','browser','portal','streaming','download','downloads','ringtone','messaging','network','digital','gadget','devices','device','server','servers','linux','cable','dsl','wifi','ipod','mp3','hosting','domain'}
    anchors = {'microsoft','yahoo','google','aol','msn','web','online','users','windows','phones','music','space','video','technology','broadband','wireless','browser','portal','streaming','download','ringtone','gadget','linux','ipod','mp3'}
    tech = len(words & core)
    if tech < 2 or not (words & anchors):
        return -1
    sp = {'team','teams','coach','game','games','season','points','league','cup','football','basketball','baseball','win','wins','scored','goal','match','pitcher','touchdown','playoff','tournament','player','players','fans'}
    if len(words & sp) >= tech:
        return -1
    biz = {'shares','stocks','investors','company','companies','profit','revenue','sales','merger','acquisition','executive','economy','billion','dollars','market','markets','oil','crude','banks','business','deal','deals','chief','securities','nasdaq'}
    if len(words & biz) >= tech and not (words & {'microsoft','yahoo','google','web','online','users','windows','phones','music','space','video','technology'}):
        return -1
    return 3

def lf_business_oil_prices(text):
    import re
    t = text.lower()
    if not re.search(r'\b(oil|crude|opec|petroleum|gasoline|heating oil|natural gas|barrel|barrels)\b', t):
        return -1
    if not re.search(r'\b(prices?|slid|fell|rose|gained|dropped|traded|settled|cents|demand|supply|output|production|refinery|inventories|stockpile)\b', t):
        return -1
    if re.search(r'\b(militants|insurgents|troops|soldiers|killed|explosion|bombing|attack)\b', t):
        return -1
    return 2

def lf_business_exec_leadership(text):
    import re
    t = text.lower()
    if re.search(r'\b(microsoft|yahoo|google|aol|msn|ibm|intel|oracle|apple|dell|cisco|ebay|amazon|netscape)\b', t):
        return -1
    if not re.search(r'\b(company|corp|corporation|inc|ltd|firm|bank|business|enterprise|holdings)\b', t):
        return -1
    if not re.search(r'\b(chief executive|ceo|cfo|chief financial|chief operating|president|chairman|board of directors|managing director|vice president)\b', t):
        return -1
    if re.search(r'\b(stepped down|step down|resign|resigned|retire|retired|appointed|fired|ousted|succeeded|replaced|took over|take over|left the company|quit|laid off)\b', t):
        return 2
    return -1

LFS = [lf_world_politics, lf_world_conflict, lf_sports_competition, lf_sports_results, lf_business_earnings, lf_business_economy, lf_technology_computing, lf_technology_science, lf_business_fx_commodities, lf_world_mideast_nuclear, lf_sports_cricket_terms, lf_business_corporate_action, lf_sports_scoring_recap, lf_scitech_consumer_electronics, lf_business_retail_holiday, lf_business_corporate_distress, lf_business_deals_ma, lf_sports_team_league_news, lf_scitech_telecom_security, lf_business_pharma_drug, lf_business_labor_employment, lf_world_affairs_balance, lf_business_market_balance, lf_scitech_web_services, lf_business_oil_prices, lf_business_exec_leadership]
