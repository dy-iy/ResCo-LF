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

LFS = [lf_world_diplomacy, lf_world_conflict, lf_sports_events, lf_sports_play, lf_business_companies, lf_business_finance, lf_tech_devices, lf_science_research, lf_business_workplace_lex, lf_world_crisis_authorities, lf_science_biology_ancient, lf_world_korea_security, lf_business_banking_regulation]
