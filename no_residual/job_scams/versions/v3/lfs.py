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

LFS = [lf_daily_cash_promise, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_stacked_role_slashes, lf_professional_hiring_discourse]
