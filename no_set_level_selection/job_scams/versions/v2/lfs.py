"""英文招聘广告的初始规则。正常职位为 0，疑似诈骗职位为 1。"""

ABSTAIN = -1


def lf_daily_cash_promise(text):
    """承诺每天轻松赚取数百元现金。"""
    import re
    if re.search(r"\b(?:earn|make|get paid)\b.{0,20}[$£€]\s*\d{3,}\b.{0,30}"
                 r"\b(?:per day|a day|daily)\b", text.lower()):
        return 1
    return ABSTAIN


def lf_spare_time_income(text):
    """强调利用居家或闲暇时间快速赚钱。"""
    import re
    text = text.lower()
    flexible = re.search(r"\b(?:from home|at home|spare time|free time|work anytime)\b", text)
    if flexible and re.search(r"\b(?:cash|extra income|daily pay|easy money|start earning)\b", text):
        return 1
    return ABSTAIN


def lf_no_fee_pitch(text):
    """用零启动费用和低门槛吸引应聘者。"""
    import re
    text = text.lower()
    no_fee = re.search(r"\b(?:(?:no|zero) start[- ]?up fees?|never any fees|free to start)\b", text)
    if no_fee and re.search(r"\b(?:no (?:any )?experience|earn|cash|own hours)\b", text):
        return 1
    return ABSTAIN


def lf_experience_requirement(text):
    """要求明确年限的相关工作经验。"""
    import re
    text = text.lower()
    if re.search(r"\b\d+\+?\s+years?['’]?\s+(?:of )?(?:relevant |professional )?experience\b", text):
        return 0
    return ABSTAIN


def lf_software_stack(text):
    """软件开发岗位列出具体语言或技术栈。"""
    import re
    text = text.lower()
    if re.search(r"\b(?:developer|engineer|programmer|software development)\b", text) and re.search(
        r"\b(?:javascript|python|java|ruby|php|mysql|linux|html|css)\b", text
    ):
        return 0
    return ABSTAIN


def lf_team_responsibilities(text):
    import re
    text = text.lower()
    duties = re.search(r"\b(?:responsibilities|duties|responsible for)\b", text)
    if not duties:
        return ABSTAIN
    collab = re.search(r"\b(?:work closely with|collaborate with|report(?:s|ing)? to|liaise with)\b", text)
    if not collab:
        return ABSTAIN
    scam_pitch = re.search(r"\b(?:no experience (?:necessary|required)|unlimited commission|no fees to pay|sign up today|click on|visit us at|positions? (?:is|are) open right now|only one .{0,20}position|start earning today|great opportunity|exciting challenges)\b", text)
    if scam_pitch:
        return ABSTAIN
    return 0




def lf_scam_corp_overview_lex(text):
    t = text.lower()
    head = t[:500]
    pos = ["corporate overview", "global provider", "headquartered", "employ approximately", "employees", "countries", "products, systems and services", "products systems and services", "business segments", "industry leader", "worldwide", "global company", "leading global", "founded in", "publicly traded", "combined", "operations in", "discoveries"]
    neg = ["qualifications", "requirements", "key responsibilities", "you will", "we are seeking", "years of experience", "bachelor", "salary range", "benefits include", "apply now"]
    hits = 0
    score = 0.0
    for p in pos:
        if p in head:
            hits += 1
            score += 2.0
        elif p in t:
            hits += 1
            score += 1.0
    for n in neg:
        if n in t:
            score -= 1.5
    if hits >= 2 and score >= 2.0:
        return 1
    return -1

def lf_scam_clerical_generic_lex(text):
    t = text.lower()
    cls = ["performs other duties as assigned", "other duties as assigned", "as needed", "as required", "may answer", "may be required", "answer incoming calls", "answers incoming calls", "greets visitors", "direct calls", "take messages", "sort and distribute mail", "file correspondence", "front desk", "reception area", "multitask", "multitasking", "fax", "scan", "take messages"]
    neg = ["years of experience", "years experience", "bachelor", "degree", "proven track record", "expertise", "proficiency", "certification", "knowledge of", "salary range", "qualifications", "requirements", "software", "engineering", "develop"]
    hits = 0
    for c in cls:
        if c in t:
            hits += 1
    negs = 0
    for n in neg:
        if n in t:
            negs += 1
    if hits >= 3 and hits - 1.5 * negs >= 2:
        return 1
    return -1

def lf_non_scam_team_culture_lex(text):
    t = text.lower()
    early = t[:300]
    pos = ["join our team", "join the team", "join us", "we are seeking", "we're looking for", "we are looking for", "fast-growing", "fast growing", "growing company", "product team", "life/work balance", "work/life balance", "health benefits", "vacation", "stock options", "equity", "direct impact", "cross-functional", "customer service", "client location", "high volume", "compliance", "safety", "guidelines", "financial results", "training", "career growth", "collaborate", "stakeholders"]
    neg = ["work from home", "no experience", "make money", "earn cash", "weekly pay", "daily pay", "urgent", "immediately", "no fee", "limited spots", "guaranteed", "easy money"]
    hits = 0
    score = 0
    for p in pos:
        if p in t:
            hits += 1
            if p in early:
                score += 2
            else:
                score += 1
    for n in neg:
        if n in t:
            score -= 2
    if hits >= 3 and score >= 3:
        return 0
    return -1

def lf_scam_slash_title_typo(text):
    import re
    t = text.lower()
    if re.search(r"(data entry|customer service|receptionist|administrative|admin|payroll|clerk|assistant)[a-z ]{0,20}/\s*[a-z .]{3,30}/\s*[a-z .]{3,30}", t):
        return 1
    if re.search(r"\b(administartive|asistance|assistence|receiptionist|managment|recieve|responsibilty|oppurtunity|experiance|assistence)\b", t):
        return 1
    if re.search(r"\b(needed|hiring now|urgent|immediately)\b", t) and re.search(r"part[\s-]?time.{0,40}full[\s-]?time|full[\s-]?time.{0,40}part[\s-]?time", t):
        return 1
    return -1

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_team_responsibilities, lf_scam_corp_overview_lex, lf_scam_clerical_generic_lex, lf_non_scam_team_culture_lex, lf_scam_slash_title_typo]
