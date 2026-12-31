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







def lf_clerk_vague_posting(text):
    import re
    t = text.lower()
    if len(t) < 200:
        return -1
    mash = re.search(r'(?:clerk|assistant|receptionist|representative|entry)\s*[/,]\s*[a-z ]{0,25}(?:clerk|assistant|receptionist|representative|service|entry|office|payroll)', t)
    duties = re.search(r'other duties as assigned|answer(?:ing)? (?:incoming |all )?(?:calls|telephone|lines)|greet(?:s|ing)? (?:and direct )?(?:visitors|callers)|fil(?:e|ing),? fax|data entry', t)
    hard = re.search(r'\b\d+\+?\s*years?\b|bachelor|master|degree in|proficiency in|required skills|qualifications|certification', t)
    vague = len(re.findall(r'as needed|as required|when appropriate|other duties|as assigned|other tasks', t))
    if mash and duties and not hard:
        return 1
    if duties and vague >= 2 and not hard:
        return 1
    return -1

def lf_scam_pitch_balance(text):
    import re
    t = text.lower()
    n = len(t)
    if n < 300:
        return -1
    scam = ['work from home', 'no experience', 'anyone can', 'earn up to', 'make money',
            'extra income', 'immediate start', 'start immediately', 'apply today', 'weekly pay',
            'paid weekly', 'training provided', 'no degree', 'hiring now', 'urgent hire',
            'fast cash', 'get paid', 'unlimited income', 'unlimited earnings', 'unlimited commission',
            'daily pay', 'sign up today', 'start earning', 'no fees']
    prof = ['responsibilities', 'qualifications', 'requirements', 'years of experience',
            'bachelor', 'master', 'degree in', 'proficiency', 'benefits', '401k',
            'health insurance', 'collaborate', 'cross-functional', 'stakeholders',
            'salary', 'team', 'client', 'reports to', 'preferred', 'engineering',
            'development', 'leadership', 'budget', 'strategy', 'product']
    sc = sum(1 for w in scam if w in t)
    pr = sum(1 for w in prof if w in t)
    if sc < 2:
        return -1
    tail = t[int(n * 0.65):]
    sc_t = sum(1 for w in scam if w in tail)
    pr_t = sum(1 for w in prof if w in tail)
    net = sc - 0.5 * pr + (sc_t - 0.5 * pr_t)
    if net >= 2.0:
        return 1
    return -1



def lf_scam_vacancy_apply_pattern(text):
    import re
    t = text.lower()
    pats = [r"apply before (the )?deadline", r"forward (their|your) (cv|resume)", r"fast processing of (your |the )?application", r"job vacancies?\s*@", r"vacanc(y|ies)\s*(@|:)", r"interested (person|applicants|candidates) should (forward|send|contact)", r"(great )?opportunit(y|ies) @", r"apply before\b", r"only (shortlisted|selected) candidates? will be contacted", r"interviews? (will be )?(held|conducted) on whatsapp"]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_prof_role_lexicon(text):
    t = text.lower()
    if len(t) < 250:
        return -1
    pos = ["responsibilities", "qualifications", "requirements", "benefits", "team", "experience", "role", "development", "position", "skills", "degree", "candidates", "opportunity", "environment", "management", "company", "apply"]
    neg = ["work from home", "no experience", "weekly pay", "fast processing", "earn money", "easy money", "limited slots", "immediate start", "send your cv", "start today", "make money", "unlimited earning", "act now", "guaranteed"]
    sp = 0
    for p in pos:
        sp += t.count(p)
    sn = 0
    for n in neg:
        sn += t.count(n)
    if sn >= 2:
        return -1
    if sp >= 6 and sn == 0:
        return 0
    if sp >= 3 and sn == 0:
        tail = t[int(len(t) * 0.65):]
        if "team" in tail or "experience" in tail or "benefits" in tail or "skills" in tail:
            return 0
    return -1

def lf_professional_requirement_balance(text):
    t = text.lower()
    if len(t) < 300:
        return -1
    prof = ["years of experience", "bachelor", "master", "degree", "proficiency", "experience with", "experience in", "ability to", "strong communication", "team environment", "cross-functional", "self-motivated", "attention to detail", "problem solving", "track record", "project management", "stakeholders", "qualifications", "required", "preferred", "plus"]
    scam = ["no experience", "work from home", "earn", "weekly pay", "cash", "urgent", "act now", "hurry", "guaranteed", "fast processing", "limited slots", "easy money"]
    sp = 0
    for p in prof:
        sp += t.count(p)
    sn = 0
    for s in scam:
        sn += t.count(s)
    if sp >= 6 and sn == 0:
        return 0
    if sp >= 4 and sn <= 1:
        return 0
    return -1

def lf_posting_sections_structural(text):
    t = text.lower()
    scam = ["fast processing", "apply before deadline", "forward their cv", "forward your cv", "no experience needed", "no experience required", "easy money", "unlimited earning", "work from home and earn", "apply using below link", "using below link", "online submission", "complete your online submission", "commission based", "commission-only", "commission only", "performance bonus", "performance bonuses", "get paid", "great pay", "no cost", "short easy move"]
    for s in scam:
        if s in t:
            return -1
    fmt = 0
    for s in ["job title:", "role:", "relocation available", "bottom line", "industry:"]:
        if s in t:
            fmt += 1
    if fmt >= 2:
        return -1
    heads = ["responsibilities", "requirements", "qualifications", "benefits", "about the role", "what you will", "what you'll do", "who you are", "we are looking for", "we're looking for", "job description", "job duties", "essential skills", "nice to have", "preferred qualifications"]
    n = 0
    for h in heads:
        if h in t:
            n += 1
    if n >= 4:
        return 0
    if n == 3 and ("responsibilities" in t or "requirements" in t or "qualifications" in t) and ("experience" in t or "skills" in t or "degree" in t):
        return 0
    if n == 2 and ("experience" in t or "skills" in t or "degree" in t) and ("benefits" in t or "salary" in t or "compensation" in t):
        return 0
    return -1

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_clerk_vague_posting, lf_scam_pitch_balance, lf_scam_vacancy_apply_pattern, lf_prof_role_lexicon, lf_professional_requirement_balance, lf_posting_sections_structural]
