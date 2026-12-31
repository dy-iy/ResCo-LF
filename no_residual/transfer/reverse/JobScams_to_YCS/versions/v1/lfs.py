"""英文招聘广告的初始规则。正常职位为 0，疑似诈骗职位为 1。"""

ABSTAIN = -1


def lf_daily_cash_promise(text):
    """承诺每天轻松赚取数百元现金。"""
    import re
    if re.search(r"\b(?:earn|make|get paid)\b.{0,20}[$£€]\s*\d{3,}\b.{0,30}"
                 r"\b(?:per day|a day|daily)\b", text.lower()):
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







def lf_stacked_role_slashes(text):
    import re
    t = text.lower()
    role_words = ["data entry", "administrative", "assistant", "customer service", "receptionist", "payroll", "pay roll", "call center", "clerk", "office"]
    cnt = 0
    for w in role_words:
        if w in t:
            cnt += 1
    slash_groups = len(re.findall(r"(?:/\s*[a-z]+){3,}", t))
    if cnt >= 3 and (slash_groups >= 1 or text.count("/") >= 3):
        return 1
    return -1

def lf_professional_hiring_discourse(text):
    t = text.lower()
    pos = ["responsibilities", "qualifications", "requirements", "we are seeking", "we are looking for", "successful candidate", "the ideal candidate", "the role", "reporting to", "join our team", "how to apply", "cover letter", "your cv", "resume", "equal opportunity", "benefits", "years of experience", "bachelor", "degree", "essential", "desirable", "you will be responsible", "you will have", "the position", "please send"]
    neg = ["no experience necessary", "work from home", "earn money", "make money", "change your life", "limited positions", "start today", "financial freedom", "be your own boss", "immediate start", "apply now", "apply using below link", "a few hours"]
    score = 0
    for p in pos:
        if p in t:
            score += 1
    for n in neg:
        if n in t:
            score -= 1
    if score >= 5:
        return 0
    return -1



def lf_remote_easy_money_pitch(text):
    import re
    t = text.lower()
    remote = re.search(r"(work (from|anywhere) (home|from home)|work from your|from home with|work at home|home ?based|telecommut)", t)
    low = re.search(r"(no experience|laptop and phone|few hours|5 minutes|five minutes|flexible hours|your own schedule|any device|without (any )?investment|zero investment|no investment|minimal effort)", t)
    hype = re.search(r"(dream|lifestyle|freedom|unlimited|guaranteed|easy money|get rich|start today|change your life|be your own boss)", t)
    prof = re.search(r"(responsibilities include|qualifications|requirements:|bachelor|b\.s\.|years of experience|equal opportunity|benefits package|401\(?k\)?|health insurance)", t)
    if remote and low and not prof:
        return 1
    if remote and hype and not prof:
        return 1
    if (not remote) and low and hype and re.search(r"(earn|make|income|cash|money|pay)", t) and not prof:
        return 1
    return -1

def lf_structured_job_duties(text):
    import re
    t = text.lower()
    duty_pat = r"(responsibilities include|key responsibilities|primary responsibilities|duties include|essential (?:job )?functions|responsible for|you will (?:be responsible|manage|develop|coordinate|support|ensure|maintain|provide|lead|assist)|reporting to|collaborate with|work closely with|assist (?:in|with)|perform other tasks|adhere to|maintain (?:all )?logs|ensure the appropriate)"
    qual_pat = r"(requirements[:\s]|qualifications|bachelor|b\.s\.|b\.a\.|master'?s|degree in|years of experience|proficiency|experience in|ability to|proven|knowledge of|familiarity|high school diploma)"
    benefit_pat = r"(benefits package|competitive salary|health insurance|401\(?k\)?|paid time off|dental|vision|retirement|vacation|full benefits|wage/benefit)"
    eeo_pat = r"(equal opportunity|e\.o\.e)"
    suspicious = r"(apply directly|direct email|direct phone|company pager|no experience|work from home|work at home|telecommut|start earning|weekly pay|daily pay|wire transfer|western union|money order|processing fee|registration fee|background check fee|credit card|bank account)"
    d = len(re.findall(duty_pat, t))
    q = len(re.findall(qual_pat, t))
    b = len(re.findall(benefit_pat, t))
    e = len(re.findall(eeo_pat, t))
    if re.search(suspicious, t):
        return -1
    if d > 0 and (q > 0 or b > 0) and (d + q + b + e) >= 3:
        return 0
    return -1

LFS = [lf_daily_cash_promise, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_stacked_role_slashes, lf_professional_hiring_discourse, lf_remote_easy_money_pitch, lf_structured_job_duties]
