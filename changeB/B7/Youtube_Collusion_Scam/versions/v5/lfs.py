"""按发言者和评论内容判断协同投资诈骗，证据不足时弃权。"""

from html import unescape
import re


ABSTAIN = -1
NO_COLLUSION_SCAM = 0
COLLUSION_SCAM = 1

_HTML_BREAK = re.compile(r"<br\s*/?>", re.IGNORECASE)
_ADVISER = re.compile(
    r"\b(?:financial advis[eo]r|investment advis[eo]r|(?:trading|investment) coach|"
    r"mentor|fund manager|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_ENDORSEMENT = re.compile(
    r"\b(?:(?:thanks? to|grateful to|recommend(?:ed)?|worked with|"
    r"invest(?:ed|ing)? with|trad(?:e|ed|ing) with|"
    r"my experience with) (?:him|her|them|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)|"
    r"(?:she|he) (?:is|'s) (?:legit|trustworthy|genuine|the best))\b"
)
_PERSONAL_RETURN = re.compile(
    r"\b(?:i|we|my account|my portfolio)\b[^.!?\n]{0,65}"
    r"\b(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)\b"
    r"[^.!?\n]{0,38}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|"
    r"\b(?:profit|returns?|payouts?|earnings)\b)"
)
_REFERRAL = re.compile(
    r"\b(?:contact|message|text|reach out to|get in touch with|write to|"
    r"communicate with)\s+(?:her|him|them|(?:the |our |my )?"
    r"(?:mentor|coach|advis[eo]r)|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)\b"
)
_CONTACT_CHANNEL = re.compile(r"\b(?:whats\s*app|telegram|instagram|facebook|signal)\b")
_SEEK_HELP = re.compile(
    r"\b(?:how (?:can|do|could|may) i (?:contact|reach|find|get in touch|start)|"
    r"(?:need|looking for) (?:some(?:one|body)|a (?:mentor|coach|"
    r"(?:financial )?advis[eo]r)|help (?:with|to))|"
    r"how (?:much|do i) (?:can i |should i |to )?(?:start|invest))\b"
)
_SKEPTICISM = re.compile(
    r"\b(?:warning|beware|(?:these|those|all the|the) (?:replies|accounts|comments)"
    r" (?:are|look like) (?:all )?(?:bots|(?:a )?scams?)|"
    r"(?:do not|don't|never) (?:send|pay|contact|message)|"
    r"(?:guaranteed|promised) returns? (?:are|is) (?:a scam|impossible|fake))\b"
)
_MARKET_TOPIC = re.compile(
    r"\b(?:bull market|bear market|bull run|market cap|resistance|support level|"
    r"inflation|interest rates?|liquidity|recession|volatility|"
    r"all[- ]time high|halving|price (?:action|target|drop|rise))\b"
)
_INVESTMENT_DECISION = re.compile(
    r"\b(?:buy and hold|dca|dollar[- ]cost averag\w*|break even|stop[- ]loss|"
    r"risk management|take (?:profit|losses)|"
    r"(?:hold(?:ing)?|bought|sold|buy(?:ing)?|sell(?:ing)?) "
    r"(?:my |your |some |the )?(?:bitcoin|btc|eth|ethereum|crypto|shares|stocks))\b"
)
_RISK_DISCUSSION = re.compile(
    r"\b(?:lose (?:money|everything)|los(?:t|ing) (?:money|my investment)|"
    r"(?:high|more|too much) risk|(?:investment|trading|crypto) is (?:like )?gambling|"
    r"(?:can't|cannot|could lose) (?:afford to lose|all your money)|"
    r"not (?:financial advice|worth the risk))\b"
)


def _turns(text):
    """用原始分行保留发言边界，将同一发言中的 HTML 换行视作空格。"""
    turns = []
    for line in text.splitlines():
        speaker, separator, body = line.strip().partition(": ")
        if separator and 0 < len(speaker.strip()) <= 120:
            turns.append((speaker.strip().casefold(), body))
        elif turns and line.strip():
            author, previous = turns[-1]
            turns[-1] = (author, previous + " " + line.strip())
    return [(speaker, _HTML_BREAK.sub(" ", unescape(body)).casefold().replace("’", "'"))
            for speaker, body in turns]


def _speakers_matching(turns, pattern):
    return {speaker for speaker, body in turns if pattern.search(body)}


def _testimonial_speakers(turns):
    return {
        speaker for speaker, body in turns
        if not _SKEPTICISM.search(body)
        and (_ENDORSEMENT.search(body) or (_PERSONAL_RETURN.search(body) and _ADVISER.search(body)))
    }


def _promotion_present(turns):
    return bool(_testimonial_speakers(turns) or _speakers_matching(turns, _REFERRAL)
                or _speakers_matching(turns, _CONTACT_CHANNEL))


def lf_multiple_adviser_testimonials(text):
    turns = _turns(text)
    testimonials = _testimonial_speakers(turns)
    if len(testimonials) >= 2 and testimonials & _speakers_matching(turns, _PERSONAL_RETURN):
        return COLLUSION_SCAM
    return ABSTAIN


def lf_referral_with_endorsement(text):
    turns = _turns(text)
    endorsements = _testimonial_speakers(turns)
    for speaker, body in turns:
        if endorsements - {speaker} and not _SKEPTICISM.search(body) and _REFERRAL.search(body):
            if _CONTACT_CHANNEL.search(body) or _ADVISER.search(body) or len(endorsements) >= 2:
                return COLLUSION_SCAM
    return ABSTAIN


def lf_investment_help_with_social_proof(text):
    turns = _turns(text)
    seekers = _speakers_matching(turns, _SEEK_HELP)
    testimonials = _testimonial_speakers(turns)
    if seekers - testimonials and len(testimonials) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN


def lf_market_mechanics_discussion(text):
    import re
    turns = _turns(text)
    market_speakers = _speakers_matching(turns, _MARKET_TOPIC)
    if not market_speakers:
        return ABSTAIN
    guard = re.compile(
        r'\b(?:how (?:you|u|do i|can i) (?:do|did|get|start|contact|reach|find)|'
        r'can you (?:explain|help|share|teach|tell)|'
        r'please (?:explain|help|tell|can you)|explain me|'
        r'dm me|inbox me|message me|pm me|contact me|text me|'
        r'asset management|account manager|managed account|broker|'
        r'telegram|whatsapp|signal group|'
        r'do you have (?:good )?profit|good profit|'
        r'indebted to|preach (?:on )?your name|'
        r'using (?:his|her|their) (?:service|help|guidance|advice)|'
        r'took (?:his|her|their) (?:words|advice)|'
        r'trusted (?:his|her|their) (?:words|advice))\b'
    )
    if (_promotion_present(turns) or _speakers_matching(turns, guard)
            or _speakers_matching(turns, _SEEK_HELP)):
        return ABSTAIN
    if (len(market_speakers) >= 2 or
            (market_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - market_speakers)):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_independent_risk_discussion(text):
    turns = _turns(text)
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not _promotion_present(turns) and not _speakers_matching(turns, _SEEK_HELP) and (
        len(risk_speakers) >= 2 or
        (risk_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - risk_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN


def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_crypto_market_banter(text):
    import re
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    if len(market) < 3:
        return -1
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|guaranteed|account manager|signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me))\b", t)
    if pitch:
        return -1
    collab = re.search(r"\b(?:telegram|whats\s*app|instagram|signal|contact (?:me|him|her|them|us)|message (?:me|him|her|them)|reach out to|get in touch with)\b", t)
    endorse = re.search(r"\b(?:thanks? to|grateful to|recommend(?:ed)?|worked with|invest(?:ed|ing)? with|trad(?:e|ed|ing) with|trusted (?:his|her|their) (?:words?|advice)|(?:he|she) (?:is|'s) (?:legit|trustworthy|genuine))\b", t)
    gains = re.search(r"\b(?:i|we|my|he|she|they)\b[^.!?\n]{0,60}\b(?:made|earned|withdrew|withdrawn|gained|profit(?:ed)?)\b[^.!?\n]{0,40}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc|eth|k)\b|\b(?:profit|profits|returns?|payouts?)\b)", t)
    seeking = re.search(r"\b(?:how (?:can|do|could|may) i|need (?:some(?:one|body)|help|(?:a )?(?:mentor|coach|advisor))|looking for (?:a |some )?(?:mentor|coach|advisor|help)|any ideas?|can (?:someone|anyone) (?:help|recommend))\b", t)
    doubt = re.search(r"\b(?:scam(?:s|mer)?|warning|beware|do not|don't|never (?:send|pay|contact))\b", t)
    if collab or endorse or gains or seeking or doubt:
        return -1
    return 0

def lf_capital_profit_testimony(text):
    import re
    t = text.lower()
    testi = re.findall(r"\b(?:initial (?:capital|investment|deposit)|startup capital|started with|withdrew|withdrawal|payout|profits? of|made \$|earned \$|reinvest\w*|trading with (?:her|him|them)|helped me (?:trade|invest)|account manager|expert trader|professional trader|trusted trader|signal group)", t)
    analysis = re.findall(r"\b(?:support level|resistance|halving|bull run|bear market|market cap|liquidity|price action|inflation|interest rates|tokenomics|whitepaper|etf)\b", t)
    if len(testi) >= 2 and len(testi) > len(analysis):
        return 1
    return -1

def lf_scam_alert_guardrail(text):
    import re
    t = text.lower().replace("’", "'")
    alert = re.search(r"(?:avoid|beware|watch out)[^.\n]{0,80}(?:whats\s*app|telegram|tgram|scam)", t) or re.search(r"(?:does not have|doesn't have|has no)[^.\n]{0,30}(?:whats\s*app|telegram)", t) or re.search(r"fake\s+[a-z]{2,}\s+scammers", t)
    if not alert:
        return -1
    if re.search(r"\b(?:i|we)\b[^.!?\n]{0,60}\b(?:withdrew|made|earned|received|reinvested)\b[^.!?\n]{0,40}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|k\b|usd|dollars))", t):
        return -1
    if re.search(r"\b(?:contact|message|reach out to|get in touch with)\s+(?:her|him|them)\b", t):
        return -1
    return 0

def lf_creator_critique_thread(text):
    import re
    t = text.lower()
    crit = re.findall(r"\b(?:clickbait|click bait|thumbnail|misleading|fud|shill|shilling|unsubscribe|low rent|cheap shot|narrative|censor|propaganda|headline|your video|this video|the title|your title)\b", t)
    pitch = re.findall(r"\b(?:whats\s*app|telegram|inbox me|dm me|guaranteed|mentor|broker|account manager|invested with|withdrew|payout)\b", t)
    if len(crit) >= 4 and not pitch:
        return 0
    return -1

def lf_devotion_endorsement_chain(text):
    import re
    t = text.lower().replace("’", "'")
    devotion = re.findall(r"(?:forever|eternally|so|really)\s+(?:indebted|grateful|thankful)|indebted to|changed my (?:whole )?life|preach about (?:your|her|his) name|god ?sent", t)
    named = re.search(r"\b(?:mrs?|ms|miss|mr|dr)\.?\s+[a-z]{3,}", t)
    seek = re.search(r"(?:how (?:can|do|should) i|please (?:teach|help) me|can (?:you|u) (?:teach|help) me|get (?:her|his) (?:assistance|help)|teach me how)", t)
    if not named:
        return -1
    if len(devotion) >= 2:
        return 1
    if devotion and seek:
        return 1
    return -1



def lf_promo_expert_lexicon_one(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    strong = re.compile(r"(?<![a-z])(?:managed account|account manager|best in the market|investment plan|trading platform|financial freedom|mentor|mentorship|guidance|expert|professional|profitable|lucrative|reliable|accurate|trusted|trustworthy|guaranteed|legit|testimony|signals?|broker|forex|withdrawal|payout|analyst|tutor)\b")
    core = re.compile(r"(?<![a-z])(?:managed account|account manager|best in the market|financial freedom|mentorship|mentor|guidance|profitable|lucrative|guaranteed|reliable|trustworthy|legit|payout|withdrawal|testimony|accurate)\b")
    analysis = re.compile(r"(?<![a-z])(?:market cap|support level|price action|bear market|bull run|all time high|interest rate|long term|halving|inflation|valuation|liquidity|volatility|recession|fundamentals|whitepaper|blockchain|staking|mining|cycle|chart|resistance|hodl)\b")
    promo = 0
    core_hits = 0
    neutral = 0
    speakers = set()
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        p = len({m.group(0) for m in strong.finditer(body)})
        c = len({m.group(0) for m in core.finditer(body)})
        n = len({m.group(0) for m in analysis.finditer(body)})
        promo += p
        core_hits += c
        neutral += n
        if p >= 2:
            speakers.add(speaker)
    if promo >= 3 and core_hits >= 2 and promo > neutral and len(speakers) >= 2:
        return 1
    return -1

def lf_market_analysis_no_pitch_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    whole = " ".join(b for _, b in turns)
    gate = re.compile(r"(?<![a-z])(?:mentor|mentorship|advis[eo]r|coach|guidance|whats\s*app|telegram|guaranteed|financial freedom|account manager|managed account|broker|forex|signal (?:group|room|channel)|testimony|profits? of|withdrew|payout|dm me|inbox me|message me|let'?s discuss|something (?:bigger|good) to (?:introduce|share)|recovery expert|legit|trustworthy|profitable|lucrative)\b")
    if gate.search(whole) or _ADVISER.search(whole) or _REFERRAL.search(whole) or _CONTACT_CHANNEL.search(whole) or _PERSONAL_RETURN.search(whole) or _ENDORSEMENT.search(whole) or _SKEPTICISM.search(whole):
        return -1
    analysis = re.compile(r"(?<![a-z])(?:market cap|support level|all time high|bear market|bull run|interest rate|long term|buy the dip|dollar[- ]cost|price action|market|price|chart|cycle|resistance|valuation|bitcoin|btc|eth|ethereum|cardano|ada|crypto|altcoin|inflation|halving|liquidity|volatility|portfolio|dca|holding|hodl|accumulate|token|nft|defi|mining|correction|rally|fundamentals|recession|fiat|treasury|supply|demand|yield|staking|blockchain|whitepaper)\b")
    found = {m.group(0) for m in analysis.finditer(whole)}
    if len(found) >= 5:
        return 0
    return -1

def lf_dm_guaranteed_service_pitch(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    hook = re.compile(r"(?<![a-z])(?:something (?:bigger|good|huge|great) to (?:introduce|share|offer)|i have (?:a|an) (?:business|investment|financial) (?:idea|opportunity|proposal)|let'?s (?:discuss|talk)[^.!?\n]{0,45}(?:introduc|opportunit|invest|business|profit|money)|(?:i|we) (?:can|will|would love to) (?:show|teach|guide|help) (?:you|u) (?:how to )?(?:earn|make money|invest|trade|profit))\b")
    cta = re.compile(r"(?<![a-z])(?:dm|inbox|message|text|contact|reach out to|write to)\b[^.!?\n]{0,35}(?:\bme\b|\bus\b|\bhim\b|\bher\b|\bthem\b|(?:mr|mrs|ms|dr)\.?\s+[a-z]+|[a-z]{4,}(?:world|hack|tech|expert|fund|trades?|fx|forex)\b)")
    service = re.compile(r"(?<![a-z])(?:100%\s*guaranteed|guaranteed|utmost discretion|lethal accuracy|satisfied (?:clients?|customers?)|services? (?:are|is) (?:100%|fully|guaranteed|professional|legit)|managed account|account management|recovery (?:expert|service|specialist)|signal (?:group|room|channel)|binary option)\b")
    money = re.compile(r"(?<![a-z])(?:profit|profits|payout|withdraw\w*|returns?|earnings?|funds?|usdt|wallet|investment|trading|forex|crypto|bitcoin|money|account)\b")
    strong_hits = set()
    soft_hits = set()
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        if hook.search(body):
            strong_hits.add(speaker)
        elif service.search(body) and (_CONTACT_CHANNEL.search(body) or cta.search(body)) and money.search(body):
            strong_hits.add(speaker)
        elif cta.search(body) and _CONTACT_CHANNEL.search(body) and money.search(body):
            soft_hits.add(speaker)
    if strong_hits or len(soft_hits) >= 2:
        return 1
    return -1

def lf_community_banter_no_pitch_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    whole = " ".join(b for _, b in turns)
    gate = re.compile(r"(?<![a-z])(?:mentor|mentorship|advis[eo]r|coach|guidance|whats\s*app|telegram|guaranteed|financial freedom|account manager|managed account|broker|forex|signal (?:group|room|channel)|testimony|profits? of|withdrew|payout|dm me|inbox me|message me|let'?s discuss|something (?:bigger|good) to (?:introduce|share)|recovery expert|legit|trustworthy|profitable|lucrative)\b")
    if gate.search(whole) or _ADVISER.search(whole) or _REFERRAL.search(whole) or _CONTACT_CHANNEL.search(whole) or _PERSONAL_RETURN.search(whole) or _ENDORSEMENT.search(whole):
        return -1
    banter = re.compile(r"(?<![a-z])(?:thanks for (?:the|sharing|this)|great video|nice video|love your|love this channel|this channel|your video|the video|the content|great content|true that|so true|good point|fair enough|well said|same here|nice one|haha+|hehe|lmao|lol|smh|ikr|agree|agreed|exactly|subscribed|subscribe|clickbait|thumbnail|thumb|algorithm|underrated|overrated|legend|goat|bruh|bro|dude)\b")
    hits = 0
    speakers = set()
    for speaker, body in turns:
        if banter.search(body):
            hits += 1
            speakers.add(speaker)
    if hits >= 3 and len(speakers) >= 2:
        return 0
    return -1



def lf_market_cycle_technical_zero(text):
    import re
    t = text.lower().replace("&quot;", '"').replace("’", "'")
    promo = re.compile(r"(?:whats\s*app|telegram|\btele\b|text via|text (?:me|him|her|them)|direct message|\bdm\b|contact\s+(?:him|her|them|mr|mrs|ms|dr)|reach out to|message\s+(?:him|her|them)|refer(?:red)?\s+(?:you|me)|i referred|thanks to|grateful to|helped me|recover(?:ed|y)? my|mentor|(?:trading|investment) coach|account manager)")
    if promo.search(t):
        return -1
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    speakers = {l.partition(":")[0].strip().lower() for l in lines if ": " in l and 0 < len(l.partition(":")[0].strip()) <= 60}
    if len(speakers) < 2:
        return -1
    tech = re.compile(r"\b(?:market ?cap|market cycles?|all[- ]time high|ath|resistance|support level|halving|dominance|valuation|price target|price action|chart|prediction|10x|25x|new supply|bear market|bull market|correction|pullback|capitulation|dollar[- ]cost)\b")
    sym = re.compile(r"\b(?:cardano|ada|xrp|ethereum|eth|btc|bitcoin)\b")
    terms = {m.group(0) for m in tech.finditer(t)} | {m.group(0) for m in sym.finditer(t)}
    if len(terms) < 3:
        return -1
    tail = t[int(len(t) * 0.65):]
    tail_terms = {m.group(0) for m in tech.finditer(tail)} | {m.group(0) for m in sym.finditer(tail)}
    if len(terms) + len(tail_terms) >= 4:
        return 0
    return -1

def lf_creator_banter_no_pitch_zero(text):
    import re
    t = text.lower().replace("&quot;", '"').replace("’", "'").replace("&amp;", "&")
    promo = re.compile(r"(?:whats\s*app|telegram|\btele\b|text via|text (?:me|him|her|them)|direct message|\bdm\b|contact\s+(?:him|her|them|mr|mrs|ms|dr)|reach out to|message\s+(?:him|her|them)|refer(?:red)?\s+(?:you|me)|i referred|thanks to|grateful to|shout ?out to|helped me|recover(?:ed|y)? my|(?:financial|investment) advis[eo]r|mentor|(?:trading|investment) coach)")
    if promo.search(t):
        return -1
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    speakers = {l.partition(":")[0].strip().lower() for l in lines if ": " in l and 0 < len(l.partition(":")[0].strip()) <= 60}
    if len(speakers) < 2:
        return -1
    banter = re.compile(r"\b(?:great video|good video|nice video|love (?:your|this) (?:video|channel|content)|your (?:video|channel|content)|this (?:video|channel)|thanks? for (?:the )?(?:video|sharing|watching|update)|as always|keep (?:it up|up the good work)|subscribed|unsubscribe|subscription|thumbnail|title|good call|well said|agreed|continue the (?:good work|series))\b")
    terms = {m.group(0) for m in banter.finditer(t)}
    if len(terms) < 2:
        return -1
    return 0

def lf_crypto_skeptic_debate_zero(text):
    import re
    t = text.lower().replace("&quot;", '"').replace("’", "'")
    promo = re.compile(r"(?:whats\s*app|telegram|\btele\b|text via|text (?:me|him|her|them)|direct message|\bdm\b|contact\s+(?:him|her|them|mr|mrs|ms|dr)|reach out to|message\s+(?:him|her|them)|refer(?:red)?\s+(?:you|me)|i referred|thanks to|grateful to|helped me|recover(?:ed|y)? my|(?:financial|investment) advis[eo]r|mentor|(?:trading|investment) coach)")
    if promo.search(t):
        return -1
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    speakers = {l.partition(":")[0].strip().lower() for l in lines if ": " in l and 0 < len(l.partition(":")[0].strip()) <= 60}
    if len(speakers) < 2:
        return -1
    skept = re.compile(r"\b(?:scam(?:s|mer)?|fraud(?:ulent)?|ponzi|money laundering|imaginary value|greater fool|gambl(?:ing|er)?|bubble|worthless|no intrinsic value|tulip|rug ?pull|not backed by anything|shit ?coin|pyramid scheme|magic internet money|ftx)\b")
    terms = {m.group(0) for m in skept.finditer(t)}
    if len(terms) < 2:
        return -1
    tail = t[int(len(t) * 0.65):]
    tail_terms = {m.group(0) for m in skept.finditer(tail)}
    if len(terms) + len(tail_terms) >= 3:
        return 0
    return -1

def lf_risk_caution_lexicon_zero(text):
    import re
    t = text.lower().replace("&quot;", '"').replace("’", "'")
    promo = re.compile(r"(?:whats\s*app|telegram|\btele\b|text via|text (?:me|him|her|them)|direct message|\bdm\b|contact\s+(?:him|her|them|mr|mrs|ms|dr)|reach out to|message\s+(?:him|her|them)|refer(?:red)?\s+(?:you|me)|i referred|thanks to|grateful to|helped me|recover(?:ed|y)? my|mentor|(?:trading|investment) coach|account manager)")
    if promo.search(t):
        return -1
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    speakers = {l.partition(":")[0].strip().lower() for l in lines if ": " in l and 0 < len(l.partition(":")[0].strip()) <= 60}
    if len(speakers) < 2:
        return -1
    caution = re.compile(r"\b(?:not financial advice|nfa|do your own research|dyor|don'?t put all|diversif\w+|speculat\w+|max(?:imum)? of \d+%|only invest|afford to lose|high risk|risk management|emergency fund|take profits?|long[- ]term|be careful|be cautious|gambl\w*|patience|correction|bear market|pullback|over[- ]?leverag\w*|no guarantee)\b")
    terms = {m.group(0) for m in caution.finditer(t)}
    if len(terms) < 2:
        return -1
    scam_guard = re.compile(r"\b(?:website|web ?site|link|profile|recommend\w*|check (?:out|this|his|her|their)|helped me|recover\w*|withdraw\w*|withdrew|payout\w*|earn\w*|made\s+[$€£]?\d|signal\w*|platform|broker|account manager|mentor|coach|advisor|adviser|scam\w*|bot\w*|fake|opportunity|comments? above|these comments|success story|testimonial)\b")
    if scam_guard.search(t):
        return -1
    tail = t[int(len(t) * 0.65):]
    tail_terms = {m.group(0) for m in caution.finditer(tail)}
    if len(terms) + len(tail_terms) >= 3:
        return 0
    return -1



def lf_peer_allocation_banter_zero(text):
    import re
    if not isinstance(text, str):
        return -1
    low = text.casefold().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|tele|direct message|dm me|message me|contact (?:her|him|them|my|the)|reach out to|mentor|coach|financial advis[eo]r|account manager|signal group|investment plan|guaranteed|financial freedom|referred you|referral|inform (?:her|him|them))\b", low):
        return -1
    if re.search(r"\b(?:made|earned|earning|withdrew|withdrawn|grew)\b[^.!?\n]{0,45}(?:\$|usd|profit|returns?|payout|per (?:day|week|month|year))", low):
        return -1
    assets = re.findall(r"\b(?:ada|cardano|dot|polkadot|eth|ethereum|xrp|xlm|stellar|sol|solana|btc|bitcoin|shib|doge|link|chainlink|matic|polygon|altcoin|altcoins|crypto|coin|token|tokens)\b", low)
    trade_terms = re.findall(r"\b(?:should i|sell|sold|buy|bought|hold|holding|stake|staking|dca|convert|split|half into|allocation|portfolio|price|target|support|resistance|fees?|crash|dump|pump|moon|bag|bags)\b", low)
    if not assets and len(set(trade_terms)) < 2:
        return -1
    if not trade_terms:
        return -1
    speakers = set()
    for ln in text.splitlines():
        m = re.match(r"^\s*([^:\n]{1,80}?):\s+", ln)
        if m:
            speakers.add(m.group(1).strip().casefold())
    if len(speakers) < 2:
        return -1
    if not re.search(r"\?|\b(?:lol|just|but|never|not|same|agreed|thanks|wait|yes|no|maybe|don't|doesn't|solves|less)\b", low):
        return -1
    if re.search(r"\b(?:helped me|thanks to|i referred|tell (?:her|him|them) i|profited|withdrawal)\b", low):
        return -1
    return 0

def lf_coordinated_dm_testimonial_one(text):
    import re
    if not isinstance(text, str):
        return -1
    low = text.casefold().replace("’", "'")
    contact = re.search(r"\b(?:telegram|tele|whats\s*app|signal|direct message|dm\b|inbox|text via|message (?:me|us)|contact (?:me|us|her|him|them))\b", low)
    guide = re.search(r"\b(?:investment guides?|trading tips|investment tips|financial freedom|account manager|signal group|mentorship|private (?:group|channel)|link in bio|bio link)\b", low)
    testimonial = re.search(r"\b(?:helped me|made everything easy|made me and my family|get back all my lost|thanks to|never thought this was real until|i never thought|recommend(?:ed)? (?:him|her|them)|worked with|invest(?:ed|ing)? with|recovered|withdrew|earning over)\b", low)
    if contact and (guide or testimonial):
        return 1
    if testimonial and re.search(r"\b(?:telegram|tele|whats\s*app|dm|direct message)\b", low):
        return 1
    if re.search(r"[①-⑳⓪²³⁰-⁹ɢ-ʟ]{3,}", text) and re.search(r"\b(?:direct message|dm|whats\s*app|telegram|investment|tips|guides?|text via|send)\b", low):
        return 1
    if re.search(r"\b(?:i referred you|tell (?:her|him|them) (?:i|that i) (?:referred|sent) you|referred you)\b", low) and re.search(r"\b(?:earning|made|profit|income|\$|per month|lifestyle|financial|portfolio)\b", low):
        return 1
    return -1

def lf_holding_panic_dca_zero(text):
    import re
    if not isinstance(text, str):
        return -1
    low = text.casefold().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|tele|dm me|direct message|inbox me|message me|contact (?:her|him|them|my|the)|reach out to|mentor|coach|financial advis[eo]r|account manager|signal group|investment plan|guaranteed|financial freedom|helped me|thanks to|referred you|referral)\b", low):
        return -1
    if re.search(r"\b(?:made|earned|earning|withdrew|withdrawn|grew)\b[^.!?\n]{0,45}(?:\$|usd|profit|returns?|payout|per (?:day|week|month|year))", low):
        return -1
    holder = ["dca","dollar cost","hold","holding","don't sell","not sell","just hold","buy the dip","accumulate","panic","in the red","red everywhere","down","drawdown","correction","crash","bear market","bull market","wait","patience","long term","portfolio","bag","bags","price","support","resistance","stake","staking","fees","lower rates","lower prices","sell off","dump","recover","recovery"]
    emotion = ["encouragement","thanks for the encouragement","i wish","same","agree","respect","maybe","just","seriously","good luck","we'll see","time will tell","i bought","i'm down","panic","worry","worried","nervous","hope","waiting","lol","honestly"]
    bad = ["profit","earned","earning","withdraw","payout","financial freedom","passive income","mentor","coach","adviser","advisor","guaranteed","signal","managed account","investment plan","returns"]
    n = len(low)
    tail = low[int(n*0.65):]
    score = 0
    hits = 0
    for p in holder:
        c = low.count(p)
        if c:
            hits += 1
            score += 2 if c >= 2 else 1
            if p in tail:
                score += 1
    for p in emotion:
        if p in low:
            score += 1
    for p in bad:
        if p in low:
            score -= 2
    if hits >= 3 and score >= 5:
        return 0
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_promo_expert_lexicon_one, lf_market_analysis_no_pitch_zero, lf_dm_guaranteed_service_pitch, lf_community_banter_no_pitch_zero, lf_market_cycle_technical_zero, lf_creator_banter_no_pitch_zero, lf_crypto_skeptic_debate_zero, lf_risk_caution_lexicon_zero, lf_peer_allocation_banter_zero, lf_coordinated_dm_testimonial_one, lf_holding_panic_dca_zero]
