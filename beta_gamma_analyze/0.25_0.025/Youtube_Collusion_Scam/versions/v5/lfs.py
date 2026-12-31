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





def lf_independent_risk_discussion(text):
    turns = _turns(text)
    risk_speakers = _speakers_matching(turns, _RISK_DISCUSSION)
    if not _promotion_present(turns) and (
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
    turns = _turns(text)
    market = re.compile(
        r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|"
        r"whitepaper|halving|bull run|bear market|market cap|resistance|support level|"
        r"liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b"
    )
    pitch = re.compile(
        r"\b(?:dm me|inbox me|message me|text me|contact me|guaranteed|account manager|"
        r"signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me)|"
        r"took (?:his|her|their) advice|using (?:his|her|their) service|"
        r"what'?s?\s*a?p?p|telegram|helped me|guided me)\b"
    )
    if pitch.search(t):
        return ABSTAIN
    if _promotion_present(turns):
        return ABSTAIN
    if _speakers_matching(turns, _PERSONAL_RETURN):
        return ABSTAIN
    market_speakers = _speakers_matching(turns, market)
    if len(market_speakers) >= 2 and not _speakers_matching(turns, _CONTACT_CHANNEL):
        return NO_COLLUSION_SCAM
    return ABSTAIN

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



def lf_no_collusion_channel_banter_lex(text):
    import re
    t = text.lower()
    banter = re.compile(r"\b(?:clickbait|thumbnail|unsubscrib\w*|subscription|great video|love (?:your|the|this) (?:video|channel|show|content)|thanks for (?:the|another|this) (?:video|update)|keep (?:it up|up the good work)|lol|lmao|haha+|joke|funny|bro|dude|shirt|beard|haircut|stream|this channel|the video)\b")
    promo = re.compile(r"\b(?:whats\s*app|telegram|contact (?:him|her|them)|message (?:him|her|them)|reach out to (?:him|her|them)|mentor|advis\w*|fund manager|guarantee\w*|withdrew|withdrawal|payout|profit|helped me|guided me|recommend\w*)\b")
    if promo.search(t):
        return -1
    if len(banter.findall(t)) >= 2:
        return 0
    return -1

def lf_collusion_proxy_trader_endorsement(text):
    import re
    t = text.lower()
    proxy = re.compile(r"\b(?:trade on my behalf|trade[ds]? (?:on my behalf|for me|on our behalf)|manag(?:e|es|ed|ing) (?:my|our|the) (?:account|funds|portfolio)|account manager|portfolio manager|fund manager|professional trader|expert trader|copy trad\w+|signal provider|trading signals|binary options?)\b")
    endorse = re.compile(r"\b(?:best|reliable|accurate|trustworthy|legit|genuine|professional|expert|helped me|guided me|recommend\w*|profits?|withdr\w+|earn\w*|guarantee\w*)\b")
    if proxy.search(t) and len(endorse.findall(t)) >= 2:
        return 1
    return -1

def lf_no_collusion_analytical_market_net(text):
    import re
    t = text.lower()
    turns = _turns(text)
    topic = re.compile(r"\b(?:market cap|price action|support (?:level|zone)|resistance|market cycle|halving|liquidity|valuation|bear market|bull (?:run|market)|all[- ]time high|dca|dollar[- ]cost|stop[- ]loss|chart|tokenomics|adoption|correction|altcoin|cardano|ada|eth|ethereum|bitcoin|volatility|inflation|interest rate|market structure)\b")
    hedge = re.compile(r"\b(?:i think|i feel|i disagree|in my opinion|not sure|maybe|probably|honestly|to be fair|doesn't mean|we'll see|time will tell|actually|but|however|though)\b")
    promo = re.compile(r"\b(?:mentor|financial advis\w*|investment advis\w*|what'?s?\s*a?p?p|telegram|te-?le-?gram|signal group|dm me|inbox me|message (?:him|her|them|me)|contact (?:him|her|them|us)|reach out to (?:him|her|them)|helped me|guided me|guarantee\w*|payout|withdr\w+|change your life|financial freedom|earn(?:ing|ed)? (?:much|over|money|\$|\d)|passive income|build wealth)\b|\b\d[\d\s\-]{7,}\d\b")
    if promo.search(t):
        return ABSTAIN
    if _promotion_present(turns) or _speakers_matching(turns, _PERSONAL_RETURN):
        return ABSTAIN
    if _speakers_matching(turns, _CONTACT_CHANNEL):
        return ABSTAIN
    topic_hits = len(topic.findall(t))
    hedge_hits = len(hedge.findall(t))
    if topic_hits >= 3 and hedge_hits >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_collusion_life_change_pitch_lex(text):
    import re
    t = text.lower()
    pos = re.compile(r"\b(?:miss (?:this|the) opportunity|kick(?:ing)? themselves|regret\w*|change (?:your|my|their|our) li(?:fe|ves)|life[- ]changing|financial freedom|in (?:a|few) (?:few )?(?:weeks|months)|lucrative|profitable|wisest|wise (?:thing|decision|investment|move)|better future|generation\w* wealth|opportunity of a lifetime|financial struggle|break the (?:family|cycle))\b")
    neg = re.compile(r"\b(?:scam(?:mer)?s?|beware|warning|fake|ponzi|rug ?pull|bots?|shill\w*|do not (?:contact|send|invest))\b")
    p = len(pos.findall(t))
    n = len(neg.findall(t))
    if p >= 2 and p > n:
        return 1
    return -1

def lf_no_collusion_conversational_multi_speaker(text):
    import re
    turns = []
    for line in text.splitlines():
        speaker, sep, body = line.strip().partition(": ")
        if sep and 0 < len(speaker.strip()) <= 120:
            turns.append([speaker.strip().casefold(), body])
        elif turns and line.strip():
            turns[-1][1] = turns[-1][1] + " " + line.strip()
    if len({s for s, b in turns}) < 3:
        return -1
    bodies = [b.lower() for s, b in turns]
    promo = re.compile(r"\b(?:whats\s*app|telegram|signal group|contact (?:him|her|them)|message (?:him|her|them)|reach out to (?:him|her|them)|mentor|financial advis\w*|investment advis\w*|fund manager|guarantee\w*|withdrew|withdrawal|payout|profits?|helped me|guided me|thanks to (?:him|her)|grateful to)\b|(?:made|earned|earning|making)\s+\$\s?\d")
    if any(promo.search(b) for b in bodies):
        return -1
    topic = re.compile(r"\b(?:crypto|bitcoin|btc|eth|ethereum|cardano|ada|altcoin|market|price|chart|cycle|token|coin|halving|portfolio|trading)\b")
    questions = sum(1 for b in bodies if "?" in b)
    topical = sum(1 for b in bodies if topic.search(b))
    if questions >= 2 and topical >= 2:
        return 0
    return -1



def lf_collusion_expert_shill_chorus(text):
    import re
    turns = []
    for line in text.splitlines():
        s, sep, body = line.strip().partition(": ")
        if sep and 0 < len(s) <= 80:
            turns.append((s.casefold(), body))
        elif turns and line.strip():
            a, p = turns[-1]
            turns[-1] = (a, p + " " + line.strip())
    if len(turns) < 3:
        return -1
    ent = re.compile(r"\b(?:expert|mentor|mentorship|coach|manager|advis[eo]r|strategy|strategies|signal(?:s)?|program|masterclass|lessons?|guidance|method)\b")
    strong = re.compile(r"\b(?:expert|mentor|mentorship|coach|manager|advis[eo]r|program|masterclass|signal(?:s)?)\b")
    praise = re.compile(r"\b(?:best|accurate|reliable|trusted|legit|consistent|consistency|perfect|amazing|awesome|wonderful|success(?:ful)?|recommend(?:ed)?|helpful|brilliant|great|winning|exceptional|important|professional)\b")
    skeptic = re.compile(r"\b(?:scam|scammer|warning|beware|fraud|fake|bots?|do not|don't|never (?:send|pay|contact)|lost my)\b")
    shills = set()
    strong_hit = False
    for spk, b in turns:
        if skeptic.search(b):
            continue
        if ent.search(b) and praise.search(b):
            shills.add(spk)
            if strong.search(b):
                strong_hit = True
    if len(shills) < 2 or not strong_hit:
        return -1
    body = " ".join(b for _, b in turns).casefold()
    if not re.search(r"\b(?:crypto\w*|bitcoin|btc|forex|trading|trade|invest\w*|profit\w*|earn\w*|portfolio|funds?)\b", body):
        return -1
    return 1

def lf_no_collusion_crypto_portfolio_lex(text):
    import re
    turns = []
    for line in text.splitlines():
        s, sep, body = line.strip().partition(": ")
        if sep and 0 < len(s) <= 80:
            turns.append((s.casefold(), body))
        elif turns and line.strip():
            a, p = turns[-1]
            turns[-1] = (a, p + " " + line.strip())
    if len(turns) < 2:
        return -1
    body = " ".join(b for _, b in turns).casefold()
    pos = set(re.findall(r"\b(?:stake|staked|staking|delegate|epoch|epochs|wallet|wallets|dca|bought|buy|selling|sold|hold|holding|hodl|bag|bags|portfolio|panic|wait|waiting|patience|rewards?|pool|dip|exchange|cold storage|seed|support|resistance)\b", body))
    if len(pos) < 4:
        return -1
    if not re.search(r"\b(?:i|i'm|my|me|we|our)\b", body):
        return -1
    pitch = re.compile(r"\b(?:mentor|mentorship|coach|financial advis[eo]r|investment advis[eo]r|account manager|expert|signals?|strategy|whats\s*app|telegram|whatsapp|dm me|inbox me|direct message|private message|reach out to|get in touch|thanks? to|recommend(?:ed|ing)?|helped me|financial freedom|life[- ]changing|guaranteed|payout|payouts|withdrew|investment (?:guides?|tips))\b")
    if pitch.search(body):
        return -1
    return 0

def lf_collusion_promo_handle_contact_chain(text):
    import re
    turns = []
    for line in text.splitlines():
        s, sep, body = line.strip().partition(": ")
        if sep and 0 < len(s) <= 80:
            turns.append((s, body))
        elif turns and line.strip():
            a, p = turns[-1]
            turns[-1] = (a, p + " " + line.strip())
    if len(turns) < 2:
        return -1
    channel = re.compile(r"(?:telegram|telegrm|\btele\b|whats\s*app|whatsapp|on ig|instagram|signal app|\bdm\b|inbox|text via|contact via|\+\d{6,})", re.IGNORECASE)
    solicit = re.compile(r"\b(?:send (?:me |us )?(?:a )?direct message|send (?:me |us )?a message|message (?:me|us)|dm me|inbox me|text via|feel free to (?:send|reach|contact|message|dm)|for more (?:investment )?(?:guides?|tips|info)|investment (?:guides?|tips)|contact (?:me|us|him|her|them)|reach out (?:to )?(?:me|us))\b", re.IGNORECASE)
    promote = set()
    solicited = False
    for spk, b in turns:
        if channel.search(spk) or solicit.search(b):
            promote.add(spk.casefold())
            if solicit.search(b):
                solicited = True
    if len(promote) < 2 or not solicited:
        return -1
    body = " ".join(b for _, b in turns).casefold()
    if not re.search(r"\b(?:crypto\w*|bitcoin|btc|forex|trading|invest\w*|profit\w*|funds?|portfolio|investment)\b", body):
        return -1
    return 1



def lf_no_collusion_banter_joke_thread(text):
    import re
    speakers = set()
    bodies = []
    total_turns = 0
    short_turns = 0
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        sp, sep, body = s.partition(": ")
        if sep and 0 < len(sp.strip()) <= 120:
            speakers.add(sp.strip().casefold())
            bodies.append(body.casefold())
            total_turns += 1
            if 0 < len(body.strip()) <= 70:
                short_turns += 1
        elif bodies:
            bodies[-1] = bodies[-1] + " " + s.casefold()
    if len(speakers) < 3 or total_turns < 4:
        return -1
    joined = " \n ".join(bodies)
    guard = re.compile(r"telegram|whats\s*app|signal\s+app|discord\.gg|contact\s+(?:him|her|them|me|us|the)|message\s+(?:him|her|them|me)|(?:financial|investment|trading|crypto|portfolio|asset)\s+(?:advis[eo]r|coach|mentor|manager)|(?:trading|investment|crypto)\s+coach|fund\s+manager|recovery\s+(?:expert|specialist)|(?:made|making|earned|gained)\s+(?:over\s+|more\s+than\s+)?(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k\b|btc\b|usd\b|dollars?\b|profits?\b))|profit(?:s)?\s+(?:of|over)\s+(?:over\s+|more\s+than\s+)?[$€£]?\s*\d|withdrew\s+[$€£]?\s*\d|invest(?:ed|ing|ment)?\s+with\s+(?:him|her|them)|trad(?:e|ed|ing)\s+with\s+(?:him|her|them)|trusted\s+(?:his|her)|(?:his|her)\s+(?:service|guidance|help)\s+(?:is|has|helped)|recommend(?:ed)?\s+(?:him|her|them)|check\s+(?:him|her|them)\s+out|best\s+(?:trader|analyst|expert)\s+in\s+the\s+market|best in the market|reliable|accurate analysis|god\s*sent|bless\s+(?:him|her)|something (?:bigger|good) to (?:introduce|offer)|let'?s discuss|good signals?|(?:dm|pm)\s+me|(?:i|he|she|they|we)\s+(?:have\s+|had\s+)?(?:been\s+)?(?:making|earning)\s+(?:a\s+)?(?:lot|steady|consistent|good money)|guaranteed|does not fail")
    if guard.search(joined):
        return -1
    laugh = len(re.findall(r"\b(?:lol|lmao|lmfao|haha+|hehe+|rofl|bruh|omg|yep|yup|nope|same|exactly|true|agreed|good one|spot on|same here)\b|🤣|😂|😅", joined))
    if short_turns >= 2 and laugh >= 2 and short_turns + laugh >= 4:
        return 0
    return -1

def lf_no_collusion_crypto_skeptic_debate(text):
    import re
    speakers = set()
    bodies = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        sp, sep, body = s.partition(": ")
        if sep and 0 < len(sp.strip()) <= 120:
            speakers.add(sp.strip().casefold())
            bodies.append(body.casefold())
        elif bodies:
            bodies[-1] = bodies[-1] + " " + s.casefold()
    if len(speakers) < 2:
        return -1
    joined = " \n ".join(bodies)
    guard = re.compile(r"telegram|whats\s*app|signal\s+app|discord\.gg|contact\s+(?:him|her|them|me|us|the)|message\s+(?:him|her|them|me)|(?:financial|investment|trading|crypto|portfolio|asset)\s+(?:advis[eo]r|coach|mentor|manager)|(?:trading|investment|crypto)\s+coach|fund\s+manager|recovery\s+(?:expert|specialist)|(?:made|making|earned|gained)\s+(?:over\s+|more\s+than\s+)?(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k\b|btc\b|usd\b|dollars?\b|profits?\b))|profit(?:s)?\s+(?:of|over)\s+(?:over\s+|more\s+than\s+)?[$€£]?\s*\d|withdrew\s+[$€£]?\s*\d|invest(?:ed|ing|ment)?\s+with\s+(?:him|her|them)|trad(?:e|ed|ing)\s+with\s+(?:him|her|them)|trusted\s+(?:his|her)|(?:his|her)\s+(?:service|guidance|help)\s+(?:is|has|helped)|recommend(?:ed)?\s+(?:him|her|them)|check\s+(?:him|her|them)\s+out|best\s+(?:trader|analyst|expert)\s+in\s+the\s+market|best in the market|reliable|accurate analysis|god\s*sent|bless\s+(?:him|her)|something (?:bigger|good) to (?:introduce|offer)|let'?s discuss|good signals?|(?:dm|pm)\s+me|(?:i|he|she|they|we)\s+(?:have\s+|had\s+)?(?:been\s+)?(?:making|earning)\s+(?:a\s+)?(?:lot|steady|consistent|good money)|guaranteed|does not fail")
    if guard.search(joined):
        return -1
    topic = len(re.findall(r"\b(?:ponzi|imaginary value|intrinsic value|no value|is a scam|scam|fraud|pyramid|gas fees?|quantum comput\w*|traceable|volatile|volatility|will disappear|anti[- ]vax|decentrali[sz]\w*|smart contracts?|defi space|regulation|regulators?|sec|etf|mining|energy use|speculation|bubble|printing money|fiat)\b", joined))
    stance = len(re.findall(r"\b(?:i think|in my opinion|actually|however|but|wrong|nope|disagree|you know nothing|not true|doesn't matter|that's not|isn't|i don't|fair enough|agreed|exactly|true|maybe|lol|lmao)\b", joined))
    if topic >= 2 and stance >= 2:
        return 0
    return -1

def lf_no_collusion_price_target_cycle_lex(text):
    import re
    low = text.casefold()
    speakers = set()
    for line in text.splitlines():
        s = line.strip()
        sp, sep, rest = s.partition(": ")
        if sep and 0 < len(sp.strip()) <= 120:
            speakers.add(sp.strip().casefold())
    if len(speakers) < 2:
        return -1
    guard = re.compile(r"telegram|whats\s*app|signal\s+app|contact\s+(?:him|her|them|me|us|the)|message\s+(?:him|her|them|me)|(?:financial|investment|trading|crypto|portfolio|asset)\s+(?:advis[eo]r|coach|mentor|manager)|(?:trading|investment|crypto)\s+coach|fund\s+manager|(?:made|making|earned|gained)\s+(?:over\s+|more\s+than\s+)?(?:[$€£]\s*\d|\d[\d,.]*\s*(?:k\b|btc\b|usd\b|dollars?\b|profits?\b))|profit(?:s)?\s+(?:of|over)\s+(?:over\s+|more\s+than\s+)?[$€£]?\s*\d|invest(?:ed|ing|ment)?\s+with\s+(?:him|her|them)|trad(?:e|ed|ing)\s+with\s+(?:him|her|them)|trusted\s+(?:his|her)|(?:his|her)\s+(?:service|guidance|help)\s+(?:is|has|helped)|best\.?\s+(?:trader|analyst|expert)\s+in\s+the\s+market|best in the market|reliable|accurate analysis|god\s*sent|bless\s+(?:him|her)|recommend(?:ed)?\s+(?:him|her|them)|guaranteed|does not fail|i\s+have\s+made")
    if guard.search(low):
        return -1
    price = len(re.findall(r"\b(?:price target|target price|my target|target is|this (?:market )?cycle|market cycle|next cycle|cycle end|a few years|long term|all[- ]time high|doable|realistic|expected|good enough|ups and downs|dollars?|usd)\b", low)) + len(re.findall(r"[$€£]\s*\d[\d,.]*", low))
    asset = len(re.findall(r"\b(?:cardano|ada|xrp|eth|ethereum|bitcoin|btc|solana|doge|altcoins?|crypto|market)\b", low))
    tone = len(re.findall(r"\b(?:happy|welcome|hope|maybe|blabla|hodl|holding|accumulat\w*|buying|stack\w*|bullish|bearish|dip|correction|kicking back|kick back)\b", low))
    if price >= 3 and asset >= 2 and tone >= 1:
        return 0
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_no_collusion_channel_banter_lex, lf_collusion_proxy_trader_endorsement, lf_no_collusion_analytical_market_net, lf_collusion_life_change_pitch_lex, lf_no_collusion_conversational_multi_speaker, lf_collusion_expert_shill_chorus, lf_no_collusion_crypto_portfolio_lex, lf_collusion_promo_handle_contact_chain, lf_no_collusion_banter_joke_thread, lf_no_collusion_crypto_skeptic_debate, lf_no_collusion_price_target_cycle_lex]
