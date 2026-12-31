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
            'paid weekly', 'flexible hours', 'part time', 'cash', 'training provided',
            'no degree', 'hiring now', 'urgent hire', 'fast cash', 'get paid', 'unlimited']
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
    if net >= 1.5:
        return 1
    return -1

LFS = [lf_daily_cash_promise, lf_spare_time_income, lf_no_fee_pitch, lf_experience_requirement, lf_software_stack, lf_clerk_vague_posting, lf_scam_pitch_balance]
