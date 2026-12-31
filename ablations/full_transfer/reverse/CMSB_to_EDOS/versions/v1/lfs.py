"""CMSB 英文短文本初始规则。0 表示无性别歧视，1 表示有性别歧视。"""

ABSTAIN = -1


def lf_sexist_exclusion(text):
    """以性别为由否定参与某项活动的资格或能力。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:stop saying|who says|wrong to say|myth that)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|woman|girls|females|a girl) (?:just |really )?"
                 r"(?:can't|cannot|can not|shouldn't|should not|have no business) "
                 r"(?:driv\w*|vot\w*|play\w*|lead\w*|announc\w*|call\w*|commentat\w*|talk\w* about sports)\b"
                 r"|\b(?:women|girls) (?:belong in the kitchen|don't belong in sports)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_stereotype(text):
    """把负面特质归于整个性别群体。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:not all|stop saying|sexism|misogyny|who says)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:women|girls|females) are (?:all |so |just |too )?"
                 r"(?:stupid|dumb|inferior|irrational|annoying|emotional|bad drivers|gold diggers)\b"
                 r"|\b(?:men|boys|guys) are (?:always |naturally )?"
                 r"(?:smarter|better|funnier|more capable) than (?:women|girls|females)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_insult(text):
    """直接使用带有性别贬损意味的称呼。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't call|stop calling|called me|he said|she said|sexist)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:this|that|you|she's a|she is a) (?:stupid |dumb |fucking )?"
                 r"(?:bitch|slut|whore)\b", t):
        return 1
    return ABSTAIN


def lf_sexist_disclaimer(text):
    """否认歧视后转折，紧接着针对女性群体发表评论。"""
    import re

    if re.search(r"\bnot (?:to be |being )?sexist[, ]+but\b[^.!?\n]{0,65}"
                 r"\b(?:women|woman|girls?|females?)\b", text.lower()):
        return 1
    return ABSTAIN


def lf_nonsexist_equality(text):
    """明确支持平等权利或反对性别歧视。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:don't|do not|against|oppose|but)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:gender equality|equal (?:pay|rights) for women|women deserve respect|"
                 r"respect women|stop sexism|end sexism|sexism is wrong)\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_appreciation(text):
    """明确肯定女性的能力和贡献。"""
    import re

    t = text.lower()
    if re.search(r"\b(?:not|never|but|except|despite)\b", t):
        return ABSTAIN
    if re.search(r"\b(?:strong|inspiring|talented|amazing|brilliant|successful) (?:women|woman|girls)\b"
                 r"|\bwomen are (?:so |truly )?(?:amazing|remarkable|strong|incredible)\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_celebration(text):
    """妇女节祝福或庆祝女性成就的表达。"""
    import re

    t = text.lower().replace("’", "'")
    if re.search(r"\bhappy #?(?:international ?)?women'?s ?day\b"
                 r"|\bcelebrat(?:e|ing) (?:all |the achievements of )?women\b", t):
        return 0
    return ABSTAIN


def lf_nonsexist_conversation(text):
    """简短的普通对话，有性别指向或辱骂线索时弃权。"""
    import re

    t = text.strip().lower()
    if re.search(r"\b(?:wom[ae]n|girls?|females?|m[ae]n|boys?|she|her|he|his|"
                 r"sex\w*|bitch\w*|sluts?|whores?|hate|stupid|idiots?)\b", t):
        return ABSTAIN
    if re.fullmatch(r"(?:mention\d+\s+)*(?:thanks|thank you|great|nice|what|where|how|when|why|"
                    r"i think|i like|i love)\b[^\n]{0,100}", t):
        return 0
    return ABSTAIN




def lf_new_nonsexist_link_women_topic(text):
    import re
    t = text.lower().replace("’", "'")
    if not ("http://" in t or "https://" in t or "www." in t or "t.co/" in t):
        return -1
    if not re.search(r"\b(women|woman|girls?|female|feminist|mothers?|mums?|moms?|wife|daughter|sister|she|her)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|women should|women belong|shouldn'?t|not capable|weaker sex"
               r"|don'?t belong|do not belong"
               r"|(?:wrong|inappropriate|unacceptable|not right)\s+for\b[^.!?]{0,35}\b(?:girls?|women|females?)\b\s+to)")
    if re.search(hostile, t):
        return -1
    return 0

def lf_new_nonsexist_appreciation_lex(text):
    t = text.lower()
    pos = ["love of a woman", "love women", "love of women", "love a woman",
           "women are beautiful", "women are powerful", "women are strong", "women are amazing",
           "women are awesome", "strong women", "amazing women", "powerful women", "brilliant women",
           "respect women", "support women", "proud of women", "women's achievements", "women leaders",
           "women are incredible", "beautiful women", "wonderful women", "women are the best",
           "girls are amazing", "women deserve", "women's rights", "gender equality",
           "women can do anything", "great women", "empowered women", "women are gems"]
    neg = ["bitch", "whore", "slut", "cunt", "stupid", "dumb", "idiot", "shut up", "annoying",
           "disgusting", "vile", "pathetic", "useless", "inferior", "kitchen", "sandwich", "barefoot",
           "too emotional", "shouldn't be allowed", "women can't", "women drivers", "hate women",
           "can't stand women", "bug me", "don't like women", "real man", "make a woman cry", "women belong"]
    p = 0
    for w in pos:
        if w in t:
            p += 1
    n = 0
    for w in neg:
        if w in t:
            n += 1
    if n > 0:
        return -1
    if p >= 1 and (p - n) >= 1:
        return 0
    return -1

def lf_new_sexist_negative_opinion_women(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|females?|girls?|ladies|she|her|feminists?)\b", t):
        return -1
    if re.search(r"(don'?t like|do not like|not a fan of|can'?t stand)\s+(how|when|that|why|the way)\b[^.]{0,30}\b(women|woman|girls?|females?)\b", t):
        return -1
    gens = r"\b(women|woman|females?|girls?|ladies|commentator|sportscaster|referee|anchor|host|reporter|pundit|driver)\b"
    pats = [
        r"(don'?t like|do not like|not a fan of|can'?t stand|can not stand|won'?t date|wouldn'?t date|never date)[^.]{0,45}" + gens,
        gens + r"[\w']{0,18}\s+[^.]{0,30}\b(bug me|bugs me|bother me|annoy|irritat|embarr?as{1,2}|a joke|too much|terrible|awful|useless|pathetic)\b",
        r"(can'?t see|wouldn'?t vote|would never vote|couldn'?t vote|never vote)[^.]{0,45}\b(woman|women|female|girl)\b",
        r"\b(woman|women|female|females?|girl)\b[^.]{0,35}\b(wouldn'?t vote|shouldn'?t be allowed|shouldn'?t be in|shouldn'?t be playing|should be at home|belong in the kitchen|make me a sandwich|inferior to men|less capable|too emotional|no business|know their place|their place is)\b",
        r"\b(real man|make a woman cry|women belong|women should be|women must be)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_nonsexist_womens_hashtag(text):
    import re
    t = text.lower()
    if not re.search(r"#(women'?s?day\w*|internationalwomensday|adaywithoutwomen|womensrights|girlpower|womenempowerment|equality|feminism|feminists?)\b", t):
        return -1
    hostile = (r"(bitch|whore|slut|cunt|stupid|dumb|idiot|shut up|annoying|disgusting|vile|pathetic|useless|inferior"
               r"|kitchen|sandwich|barefoot|real man|make a woman cry|protect women|women should|women belong|shouldn'?t|not capable|weaker sex|worse than)")
    if re.search(hostile, t):
        return -1
    pos = (r"(happy|celebrat|proud|thank|love|respect|beautiful|powerful|amazing|strong|brilliant|salute"
           r"|appreciate|empower|succeed|wish|joy|bless|inspiring|hero|great|champion|equal)")
    if re.search(pos, t):
        return 0
    return -1

def lf_new_sexist_group_generalization(text):
    import re
    t = text.lower()
    if not re.search(r"\b(women|woman|girls?|females?)\b", t):
        return -1
    if re.search(r"(not|never|aren'?t)\s+(inferior|weak|stupid|dumb|less capable|useless|incapable|less intelligent)", t):
        return -1
    pats = [
        r"\b(women|girls|females)\s+(are|r|is|be|all|just|such|so|too|very|really|like|always)\s+[^.]{0,20}\b(stupid|dumb|emotional|drama|dramatic|annoying|inferior|incompetent|useless|weak|terrible|horrible|worse|irresponsible|pathetic|a joke|bad at|disgusting|nothing but|not capable|unfit|trouble)\b",
        r"\ball (women|girls|females)\b[^.]{0,30}\b(are|be|like|want|need|think|do)\b[^.]{0,20}\b(stupid|dumb|emotional|drama|annoying|inferior|bad|terrible|worse|irresponsible|pathetic|a joke|nothing|useless|weak|incompetent|can'?t)\b",
        r"\b(women|girls|females)\s+(can'?t|cannot|could never|aren'?t capable of|are unable to)\s+(drive|think|lead|cook|play|understand|handle|be leaders?|be president|be trusted|do anything|do the job|be in charge|compete|vote|read|write)\b",
        r"\b(women|girls|females)\s+(should|must|need to)\s+(stay at home|be at home|be in the kitchen|learn to cook|know their place|be seen|obey|serve|submit|serve men)\b",
        r"\b(barefoot|back to the kitchen|in the kitchen|women drivers|woman driver|make me a sandwich|women belong|their place is)\b",
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1



def lf_nonsexist_tv_reality_fandom(text):
    import re
    t = text.lower()
    if not re.search(r'#mkr\b|\bmkr\b|my kitchen rules|\bkat\b|killer ?blondes?|#thebachelor|#bachelorette|#rhobh|#realhousewives|#loveisland|#bigbrother', t):
        return -1
    if re.search(r"\b(?:bitch|bitches|slut|sluts|whore|whores|skank|bimbo|dumb|stupid|idiot|trashy|cheap|ugly|unattractive|fat)\b", t):
        return -1
    if re.search(r"\b(?:bikini|lingerie|bra|boobs|tits|ass)\b", t):
        return -1
    if re.search(r"\b(?:women|woman|girls?|females?)\s+(?:should|belong|can'?t|are\s+(?:so|too|all)?\s*(?:emotional|stupid|weak|inferior|bad))\b", t):
        return -1
    if re.search(r"\b(stay home|stay at home|housewife|kitchen|obey|submit)\b", t):
        return -1
    return 0

def lf_sexist_negative_generalization(text):
    import re
    t = text.lower()
    neg_adjs = r'(?:emotional|hysterical|irrational|inferior|stupid|dumb|crazy|weak|petty|nasty|bitchy|dramatic|overly\s+sensitive|sensitive|incompetent|useless|bad\s+drivers?|bad\s+at|unable|incapable|illogical|inferior)'
    pats = [
        r'\b(women|woman|girls?|females?)\s+(?:are|r|is)\s+(?:(?:so|too|all|such|always|never|just|basically|generally|typically|usually)\s+){0,2}' + neg_adjs,
        r'\b(women|girls?|females?)\s+(?:can\'?t|cannot|don\'?t|never|shouldn\'?t|should not|must not)\s+(?:know|understand|play|drive|do|talk|think|lead|handle|compete|work|vote|decide|stand|wear|speak)\b',
        r'\bi\s+(?:don\'?t|do not|dont)\s+(?:expect|want|think|find)\b.{0,30}\b(woman|women|girls?|females?)\b',
        r'\b(when|if)\s+(girls|women|females?).{0,30}\b(shouldn\'?t|don\'?t|can\'?t|must not|are not supposed)\b',
        r'\bfor a (woman|girl|female)\b.{0,40}\b(sensible|logic|rational|should|expected|able|capable)\b',
        r'\bgirls nowadays\b',
        r'\btypical (woman|female|girl)\b',
        r'\b(a )?(woman|girl|female)\u2019?s? (place|job|role) is\b'
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(anti|against|not sexist|equality|equal rights|respect|empower|feminist|discriminat|stereotype)\b', t):
                return -1
            return 1
    return -1

def lf_sexist_domain_gatekeeping(text):
    import re
    t = text.lower()
    gender = r'(?:girls?|women|woman|females?|ladies|lady)'
    domain = r'(?:sports?|football|soccer|espn|nba|nfl|gaming|video\s*games?|tech(?:nology)?|science|math(?:ematics)?|cars?|mechanics?|politics|business|leadership|chess|engineering)'
    pats = [
        gender + r'.{0,40}' + domain + r'.{0,40}(?:turn (?:it|that|them)? ?off|can\'?t stand|annoying|shouldn\'?t|not for|belong|bad|clueless|no clue|know nothing|out of (?:their|her) depth)',
        gender + r'.{0,30}(?:don\'?t|do not|dont|can\'?t|cannot|never|shouldn\'?t|won\'?t)\s+(?:know|understand|play|watch|talk about|commentate|discuss|do)\b.{0,30}' + domain,
        r'(?:don\'?t|do not|dont|never|won\'?t|not)\s+(?:talk|watch|listen to|discuss|play)\s+.{0,20}' + domain + r'.{0,30}' + gender,
        gender + r'.{0,30}(?:know|understand)\s+(?:nothing|zero|sweet fa|jack)\b.{0,25}' + domain
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(equal|empower|support|encourage|allowed|welcome|can play|do play)\b', t):
                return -1
            return 1
    return -1

def lf_sexist_role_enforcement(text):
    import re
    t = text.lower()
    pats = [
        r'\b(wife|women|woman|girl|females?)\b.{0,50}\b(stay at home|stay home|stays home|housewife|homemaker|raise (my|our|the) kids|raise kids|clean(ing)? (the )?house|cook(ing)?|serve (me|him|her man)|obey|submit|submissive|belong(s)? in the kitchen)\b',
        r'\b(stay at home|stay home|housewife|homemaker|belongs? in the kitchen)\b.{0,50}\b(wife|women|woman|girl|females?|mother)\b',
        r'\b(stay home|stay at home).{0,30}\b(wife|woman|mother)\b',
        r'\b(wife|woman|girl).{0,40}\b(raise|clean|cook|serve|obey|submit|housework|kitchen)\b.{0,40}\b(home|kids|family)\b'
    ]
    for p in pats:
        if re.search(p, t):
            if re.search(r'\b(should be allowed|can choose|choice|equal|not sexist|anti|against)\b', t):
                return -1
            return 1
    return -1



def lf_new_sexist_prescriptive_roles(text):
    import re
    t = text.lower()
    group = r'\b(men|women|girls|females|female|guys|ladies|chicks|broads|boys)\b'
    if not re.search(group, t):
        return -1
    restrictive = r'(should not|shouldn\'t|must not|mustn\'t|aren\'t allowed|are not allowed|not allowed to|forbidden to|have no right to|don\'t belong|do not belong)'
    action = r'(cook|clean|make (me )?a sandwich|keep house|raise (kids|children)|behave|dress|talk|play|say|drive|earn|lead|fight|shut up|know their place|act like|be a (real )?man|be a lady|serve|obey|submit|wear|go out|vote)'
    if re.search(group + r'.{0,60}?' + restrictive + r'.{0,60}?' + action, t):
        return 1
    need = r'(need to|needs to|have to|has to|supposed to)'
    action2 = r'(cook|clean|make (me )?a sandwich|keep house|raise (kids|children)|behave|dress|shut up|know their place|serve|obey|submit|be a (real )?man|be a lady|wear)'
    if re.search(group + r'.{0,60}?' + need + r'.{0,40}?' + action2, t):
        return 1
    if re.search(r'\b(if|when)\b.{0,20}?\byou(\'re| are)\s+(female|a woman|a girl|a man)\b.{0,40}?\b(need to|have to|supposed to)\b.{0,40}?\b(cook|clean|make (me )?a sandwich|keep house|behave|dress|shut up|know their place|serve|obey|submit)\b', t):
        return 1
    return -1

def lf_new_nonsexist_quote_gender_moral(text):
    import re
    t = text.lower()
    if not re.search(r'\b(women|woman|girls|girl|females|female|men|man|males|male|mother|father|daughter|son)\b', t):
        return -1
    sexist_markers = r'(should not|shouldn\'t|must not|aren\'t allowed|can\'t|cannot|don\'t|do not|need to|needs to|hate each other|inferior|too emotional|are crazy|are stupid|are annoying|dna|genes|slut|whore|bitch|broad|cunt|make (me )?a sandwich|belong in the kitchen|shut up|protect women|men protect)'
    if re.search(sexist_markers, t):
        return -1
    has_quote = ('"' in text or '“' in text or '”' in text or '―' in text or '—' in text or re.search(r'\b(said|says|quote|quoted|wrote|according to)\b', t))
    moral_terms = ['strong','good','right','respect','mistreat','needs','emotions','think','life','love','equal','fair','human','people','kind','brave','courage','honor','proud','support','appreciate','celebrate','smart','talented','power','strength','weakness','soul','heart','mind','treated']
    count = 0
    for w in moral_terms:
        if re.search(r'\b' + w + r'\b', t):
            count += 1
    if has_quote and count >= 1:
        return 0
    if count >= 2 and re.search(r'\b(like a man|like a woman|as strong as|treated like|right to be|emotions of|think like)\b', t):
        return 0
    return -1

def lf_new_sexist_group_negative_general(text):
    import re
    t = text.lower()
    group = r'\b(women|girls|females|female|ladies|chicks|broads|bitches|you all|you girls|you women|you females)\b'
    neg = r'(hate each other|can\'t drive|cannot drive|too emotional|are crazy|are stupid|are inferior|are annoying|are all the same|are worse|don\'t know how|don\'t know anything|need to be (told|controlled)|belong in the kitchen|are drama|are bitches|are sluts|are whores|are less than|are not as (smart|strong)|don\'t deserve|are only good for|are good for nothing|fucking hate|are attention seekers|are gold diggers)'
    if re.search(r'\b(not|never|no)\b\s+(\w+\s+){0,2}(hate each other|too emotional|are crazy|are stupid|are inferior|are annoying|are all the same|are worse|can\'t drive|don\'t know)', t):
        return -1
    if re.search(group + r'.{0,70}?' + neg, t):
        return 1
    if re.search(r'\byou all\b.{0,50}?\b(hate each other|are (all )?(stupid|crazy|annoying|the same|inferior|drama))\b', t):
        return 1
    if re.search(r'\b(women|girls|females)\b.{0,30}?\b(hate each other|can\'t stand each other|backstab)\b', t):
        return 1
    return -1

def lf_new_nonsexist_meta_sexism_discourse(text):
    import re
    t = text.lower()
    if re.search(r'\b(not|isn\'t|is not|wasn\'t|was not)\s+(about\s+)?sexism\b', t):
        return 0
    if re.search(r'\b(math|data|facts|economics|reason|logic)\b.{0,40}?\bnot\s+sexism\b', t):
        return 0
    if re.search(r'\b(this|that|it|playing|saying|comment|joke|ad|show|movie)\b.{0,40}?\b(is|was|seems|sounds)\s+(so\s+|very\s+)?sexist\b', t):
        if not re.search(r'\b(not|no)\s+sexist\b', t):
            return 0
    if re.search(r'\bi (believe|think|find|consider)\b.{0,40}?\b(is|that is|this is)\s+sexist\b', t):
        return 0
    return -1



def lf_new_sexist_group_trait_negative(text):
    import re
    t = text.lower()
    if not re.search(r"\b(?:women|woman|girls|girl|females|female)\b", t):
        return -1
    trait_pat = r"\b(?:fickle|shallow|emotional|irrational|crazy|stupid|dumb|weak|inferior|dramatic|complicated|hard\s+to\s+understand|difficult\s+to\s+understand|too\s+sensitive|nagging|bad\s+at|not\s+strong|too\s+weak|incompetent|hysterical)\b"
    for m in re.finditer(r"\b(?:women|woman|girls|girl|females|female)\b", t):
        seg = t[m.start():m.start()+65]
        tm = re.search(trait_pat, seg)
        if tm:
            before = seg[:tm.start()]
            if re.search(r"\b(?:not|never|no|don'?t|aren'?t|isn'?t|without)\b", before):
                continue
            if re.search(r"\b(?:sexist|stereotype|against|stop|respect)\b", before):
                continue
            return 1
    return -1

def lf_new_sexist_role_preference_exclusion(text):
    import re
    t = text.lower()
    pats = [
        r"\b(?:hire|choose|prefer|pick|want)\s+(?:a\s+)?(?:man|male|guy|men)\s+over\s+(?:a\s+)?(?:woman|female|girl|women)\b",
        r"\b(?:would\s+not|wouldn'?t|don'?t|do\s+not)\s+want\s+(?:a\s+)?(?:woman|female|girl)\s+(?:coaching|leading|managing|on|in|as|to|for)\b",
        r"\b(?:strange|weird|odd)\s+(?:there\s+are|that)\s+(?:females?|women|girls)\s+(?:working|in|on|coaching|leading)\b",
        r"\b(?:women|woman|females?|girls?)\s+(?:shouldn'?t|should\s+not|can'?t|cannot|aren'?t|are\s+not)\s+(?:be\s+)?(?:strong|capable|able|allowed|fit|good|suitable)\b",
        r"\b(?:women|woman|females?)\s+(?:are\s+)?not\s+(?:strong|capable|able|smart|fit)\s+enough\b",
        r"\b(?:a\s+)?woman\s+(?:coaching|leading|managing)\s+my\b"
    ]
    for p in pats:
        if re.search(p, t):
            return 1
    return -1

def lf_new_sexist_hate_when_women(text):
    import re
    t = text.lower()
    if re.search(r"\bi\s+(?:hate|dislike|can'?t\s+stand|don'?t\s+like)\s+(?:it\s+)?when\s+(?:women|girls|females|a\s+woman|a\s+girl|a\s+female)\b", t):
        return 1
    if re.search(r"\bi\s+(?:hate|dislike|don'?t\s+like)\s+(?:women|girls|females)\s+who\b", t):
        return 1
    return -1

def lf_new_nonsexist_like_a_man(text):
    import re
    t = text.lower()
    if re.search(r"\blike\s+(?:a\s+)?man\b", t):
        if re.search(r"\b(?:hate|dislike|weak|inferior|stupid|dumb|belong|shouldn'?t|over\s+a\s+woman|not\s+strong|rape|sexist)\b", t):
            return -1
        return 0
    return -1

def lf_new_nonsexist_gender_epistemic_rhetorical(text):
    import re
    t = text.lower()
    if re.search(r"\bhow\s+can\s+i\s+(?:hate|dislike)\s+(?:women|girls|females)\s+when\b", t):
        return 0
    if not re.search(r"\b(?:women|woman|girls|girl|men|man|male|female|females)\b", t):
        return -1
    if re.search(r"\bi\s+(?:don'?t|do\s+not)\s+(?:really\s+)?(?:know|think|understand|see|get)\b", t):
        bad = r"\b(?:should|shouldn'?t|must|need\s+to|belong|allowed|can'?t|cannot|inferior|stupid|dumb|weak|crazy|shallow|fickle|emotional|hate|dislike|i\s+don'?t\s+like)\b"
        if re.search(bad, t):
            return -1
        return 0
    return -1

LFS = [lf_sexist_exclusion, lf_sexist_stereotype, lf_sexist_insult, lf_sexist_disclaimer, lf_nonsexist_equality, lf_nonsexist_appreciation, lf_nonsexist_celebration, lf_nonsexist_conversation, lf_new_nonsexist_link_women_topic, lf_new_nonsexist_appreciation_lex, lf_new_sexist_negative_opinion_women, lf_new_nonsexist_womens_hashtag, lf_new_sexist_group_generalization, lf_nonsexist_tv_reality_fandom, lf_sexist_negative_generalization, lf_sexist_domain_gatekeeping, lf_sexist_role_enforcement, lf_new_sexist_prescriptive_roles, lf_new_nonsexist_quote_gender_moral, lf_new_sexist_group_negative_general, lf_new_nonsexist_meta_sexism_discourse, lf_new_sexist_group_trait_negative, lf_new_sexist_role_preference_exclusion, lf_new_sexist_hate_when_women, lf_new_nonsexist_like_a_man, lf_new_nonsexist_gender_epistemic_rhetorical]
