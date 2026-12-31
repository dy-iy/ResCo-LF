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
    turns = _turns(text)
    t = text.lower()
    market = set(re.findall(r"\b(?:cardano|ethereum|bitcoin|altcoin|stablecoin|blockchain|staking|whitepaper|halving|bull run|bear market|market cap|resistance|support level|liquidity|inflation|interest rate|price action|hodl|tokenomics|defi|ada|eth|btc)\b", t))
    if (len(market) >= 3
            and not _promotion_present(turns)
            and not _speakers_matching(turns, _SEEK_HELP)
            and not _speakers_matching(turns, _PERSONAL_RETURN)
            and not _speakers_matching(turns, _ENDORSEMENT)
            and not _speakers_matching(turns, _REFERRAL)
            and not _speakers_matching(turns, _CONTACT_CHANNEL)
            and not re.search(r"\b(?:telegram|whatsapp|signal|contact|message me|dm me|inbox me|fund manager|account manager|asset management|broker|introduce you|changed my (?:entire )?life|forever (?:be )?indebted|preach on|blessed to (?:make|withdraw)|made over|good profit|guaranteed)\b", text, re.I)):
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



def lf_discussion_banter_lexicon(text):
    import re
    if len(text) < 220:
        return -1
    t = text.lower()
    promo = re.compile(
        r'\b(?:mentor|coach|advis[eo]r|account manager|portfolio manager|fund manager|'
        r'whats\W{0,2}app|whatsapp|telegram|signal app|'
        r'contact (?:us|me|him|her|them)|message (?:us|me|him|her|them)|'
        r'reach out to|get in touch|dm\b|inbox\b|'
        r'invest(?:ed|ing)? (?:with|in) (?:her|him|them|his|her|their|an? expert|mrs|mr)|'
        r'trad(?:e|ed|ing) (?:with|forex|bitcoin|btc|crypto|stocks?)|'
        r'trust(?:ed)? (?:his|her|their) (?:words?|advice|method|strategy)|'
        r'took (?:his|her|their) (?:advice|words?)|'
        r'using (?:his|her|their) (?:service|method|strategy)|'
        r'made (?:over|good|a lot|huge|great|\$|\d)|'
        r'earned (?:\$|\d|over|a lot)|'
        r'profit(?:s)? (?:from|of)|made .{0,20} profit|'
        r'withdrew|withdrawn|payouts?|'
        r'my experience with (?:her|him|them|(?:mr|mrs|ms|dr)\.?\s+[a-z]+)|'
        r'(?:she|he) is (?:legit|trustworthy|genuine)|'
        r'investment platform|guaranteed|lucrative|'
        r'\d[\d,.]*\s*(?:btc|eth|usdt)\b)\b'
    )
    if promo.search(t):
        return -1
    disc = ['i think', 'i guess', 'i feel', 'i dont know', 'in my opinion',
            'personally', 'honestly', 'maybe', 'not sure', 'makes sense', 'good point',
            'agreed', 'fair enough', 'interesting', 'said', 'saying', 'watch',
            'cycle', 'value', 'pretty', 'explain', 'explains', 'analysis', 'chart',
            'lol', 'lmao', 'haha', 'yeah', 'nah', 'hmm', 'imho', 'actually',
            'considering', 'basically', 'the thing is', 'point is']
    score = 0.0
    cutoff = int(len(t) * 0.65)
    for p in disc:
        c = t.count(p)
        if c:
            score += min(c, 2)
            score += min(t[cutoff:].count(p), 1)
    if score >= 4:
        return 0
    return -1

def lf_generic_trading_hype_chorus(text):
    import re
    hype = re.compile(
        r"(?:lucrative (?:way|investment)|(?:is|are) (?:also )?a (?:nice|great|good|sure) way to (?:invest|make)|"
        r"wise(?:st)? (?:thing|decision|move) to (?:do|make|invest)|change your life|"
        r"kick(?:ing)? (?:myself|themselves|yourselves)|miss this opportunity|"
        r"really profitable|highly profitable|best (?:time|opportunity) to (?:buy|invest)|"
        r"guaranteed (?:profit|returns?|income)|maximum profit|financial freedom|"
        r"best strategy is to (?:trade|invest)|trade with a professional|"
        r"professional (?:trader|expert|who understands)|fund manager|expert trader|"
        r"account manager|accurate (?:analysis|signal)|very reliable|"
        r"legit (?:trader|platform)|payout)")
    skept = re.compile(r"\b(?:scam(?:mer)?s?|beware|warning|bots|fake|ponzi|do not (?:send|pay|contact)|don'?t (?:send|pay|contact|trust))\b")
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^[^:]{1,120}:\s*(.*)$", s)
        if m:
            turns.append(m.group(1).lower())
        elif turns:
            turns[-1] = turns[-1] + " " + s.lower()
    if not turns:
        turns = [text.lower()]
    hit = set(i for i, body in enumerate(turns) if hype.search(body) and not skept.search(body))
    if len(hit) >= 2:
        return 1
    return -1

def lf_help_seeking_platform_advice_chain(text):
    import re
    help_p = re.compile(
        r"(?:how (?:do|can|would) i (?:find|get|locate|choose|start)|please (?:how )?(?:can|do) (?:i|someone)|"
        r"please someone (?:should )?help|i (?:lost|am losing) (?:over )?\$?\d|lost (?:my )?(?:money|investment)|"
        r"need (?:a |some )?(?:professional|expert|mentor|fund manager|account manager)|"
        r"secure (?:online )?investment platform|(?:trade|invest) on my behalf|"
        r"can(?:'t| not) (?:trade|do this) (?:on my own|myself))")
    advise_p = re.compile(
        r"(?:you (?:can|should|could) (?:acquire|get|obtain|reach|find)|"
        r"(?:good|great|reliable|trusted) (?:suggestions?|recommendations?|advice|platforms?|services?)|"
        r"i tried (?:a few|several|some)|"
        r"(?:suggestions?|advice|recommendations?) for professional (?:trading|investment)|"
        r"best strategy is to (?:trade|invest)|trade with a professional|"
        r"professional (?:trader|expert|who understands)|"
        r"guided me|helped me (?:trade|invest))")
    skept = re.compile(r"\b(?:scam(?:mer)?s?|beware|bots|warning|fake|ponzi)\b")
    turns = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^[^:]{1,120}:\s*(.*)$", s)
        if m:
            turns.append(m.group(1).lower())
        elif turns:
            turns[-1] = turns[-1] + " " + s.lower()
    if not turns:
        turns = [text.lower()]
    h = set(i for i, b in enumerate(turns) if help_p.search(b) and not skept.search(b))
    a = set(i for i, b in enumerate(turns) if advise_p.search(b) and not skept.search(b))
    if h and a and h != a:
        return 1
    return -1



def lf_multi_speaker_ticker_dialogue(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|contact (?:her|him|them)|referred|message me|dm me|mentor|advis[eo]r|coach|investment guide|withdr[ae]w\w*|payout|profits? of|earned|made \$|account manager|signal group|investment tips?)\b", t):
        return -1
    if re.search(r"\b(?:thanks to (?:him|her|them)|helped me (?:earn|make|recover)|changed my life|life[- ]changing|from an average lifestyle|grateful to)\b", t):
        return -1
    ticks = re.findall(r"\b(?:ada|cardano|dot|polkadot|eth|ethereum|xrp|btc|bitcoin|sol|solana|matic|polygon|link|chainlink|ltc|bnb|avax|shib|doge)\b", t)
    speakers = set()
    for line in text.splitlines():
        sp, sep, body = line.strip().partition(": ")
        if sep and 0 < len(sp.strip()) <= 80:
            speakers.add(sp.strip().lower())
    if len(ticks) >= 3 and len(speakers) >= 3 and t.count("?") >= 1:
        return 0
    return -1

def lf_creator_analysis_echo(text):
    import re
    t = text.lower().replace("’", "'")
    turns = {}
    for line in text.splitlines():
        sp, sep, body = line.strip().partition(": ")
        if sep and 0 < len(sp.strip()) <= 80:
            turns.setdefault(sp.strip().lower(), []).append(body.lower())
    if len(turns) < 3:
        return -1
    contact_sp = sum(1 for sp, bodies in turns.items() if any(re.search(r"whats\s*app|telegram|text via|send a (?:dm|message)|direct message", b) for b in bodies))
    endorse = re.search(r"\b(?:thanks to (?:him|her|them|mr|mrs)|helped me|made (?:me|everything)|life[- ]changing|changed my life|my first (?:experience|investment)|grateful to|withdr[ae]w\w*)\b", t)
    if contact_sp >= 2 or (contact_sp >= 1 and endorse):
        return -1
    echo = re.compile(r"\b(?:your (?:video|analysis|insights|update)|thank you for (?:your )?(?:insights|input|update|great)|great insights|when \w+ speaks|as \w+ (?:discusses|said|explains|mentioned)|prediction models?|gann cycles?|we reached (?:the )?bottom|the low is|my target|i expect|i think we (?:will|are|have)|to the bottom at|come down at least)\b")
    n = sum(1 for sp, bodies in turns.items() if any(echo.search(b) for b in bodies))
    forecast = len(re.findall(r"\b(?:bottom|low|support|resistance|target|cycle|correction|ath|top|dip|lows)\b", t))
    if n >= 2 and forecast >= 2:
        return 0
    return -1

def lf_skeptic_hype_balance(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|contact (?:her|him|them)|referred|message me|dm me|mentor|advis[eo]r|coach|investment guide|withdr[ae]w\w*|payouts?|earned over|made over \$|profit of)\b", t):
        return -1
    if re.search(r"\b(?:thanks to (?:him|her|them)|helped me|life[- ]changing|changed my life|grateful to)\b", t):
        return -1
    neg = re.findall(r"\b(?:pump and dump|overhyped|overrated|hyped|bag ?holder|dead asset|junk|rekt|wrecked|losing momentum|not sure|red flags?|don't think|doesn't make sense|too risky|gambling|fud|blew my account|scam coin|scammy|worthless|will dump|blows? \w+ out of the water|always loses|not for me|i'm not for)\b", t)
    pro = re.findall(r"\b(?:to the moon|moon|bullish|gem|best project|will explode|10x|100x|great investment|buy now|don't miss|king of this|huge potential|massive gains)\b", t)
    if len(neg) >= 2 and len(neg) >= len(pro) + 1:
        if re.search(r"\b(?:should i (?:sell|buy)|i(?:'m| am) (?:buying|selling|holding)|i bought|i sold|my portfolio)\b", t):
            return -1
        return 0
    return -1

def lf_coin_allocation_chatter(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|signal\s+group|referred|reached out|message me|dm me|contact (?:her|him|them)|mentor|advis[eo]r|coach|investment guide|screenshot|withdr[ae]w\w*|payout)\b", t):
        return -1
    if re.search(r"\b(?:thanks to (?:him|her|them)|helped me (?:earn|make|recover)|life[- ]changing|changed my life)\b", t):
        return -1
    coins = set(re.findall(r"\b(?:ada|cardano|dot|polkadot|eth|ethereum|xrp|btc|bitcoin|sol|solana|matic|polygon|link|chainlink|ltc|litecoin|bnb|avax|doge|shib)\b", t))
    alloc = re.findall(r"\b(?:should i (?:sell|buy|swap|convert|hold)|should we|convert|half into|swap|stacking|stack more|dca|dollar[- ]cost|buy the dip|buying more|pull the trigger|correction|allocation|rebalance|my portfolio|my bag|holding|sell half|entry point|take profits|buy more|sell my|bought more|sold half)\b", t)
    if len(coins) >= 2 and len(alloc) >= 1:
        return 0
    if len(coins) >= 1 and len(alloc) >= 2 and re.search(r"\b(?:i|we)\b", t):
        return 0
    return -1



def lf_coin_technical_discussion_balance(text):
    import re
    turns = _turns(text)
    speakers = {speaker for speaker, _ in turns}
    if len(speakers) < 2:
        return -1
    if _promotion_present(turns):
        return -1
    if _speakers_matching(turns, _SEEK_HELP):
        return -1
    if _speakers_matching(turns, _SKEPTICISM):
        return -1
    if _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    expert_person = re.compile(r"\b(?:expert|mentor|coach|advis[eo]r|account manager|broker)\b[^.!?\n]{0,30}\b(?:him|her|them|me|us|mr|mrs|ms|dr)\b|\b(?:mr|mrs|ms|dr)\.?\s+[a-z]+\b")
    contact_person = re.compile(r"\b(?:message|contact|text|reach|inbox|dm)\b[^.!?\n]{0,25}\b(?:me|him|her|them|us)\b")
    invest = re.compile(r"\b(?:trad\w*|invest\w*|crypto|bitcoin|btc|portfolio|account|profit\w*)\b")
    loss_word = re.compile(r"(?<!stop )\b(?:lost|lose|losing|losses)\b")
    risk_phrase = re.compile(r"stop[\s-]?loss|take\s+(?:profit|loss)|risk management")
    help_seek = re.compile(r"\b(?:can|could|would|does|did)\s+(?:anyone|anybody|someone|somebody)\b|\bhelp me\b|\bneed (?:some )?help\b|\bany(?:one|body) (?:help|know|recommend|tell)\b")
    meta_comments = re.compile(r"\bscam\w*\b[^.!?\n]{0,25}\b(?:comments?|replies|accounts)\b|\b(?:comments?|replies|accounts)\b[^.!?\n]{0,25}\bscam\w*\b")
    for speaker, body in turns:
        if contact_person.search(body):
            return -1
        if expert_person.search(body) and invest.search(body):
            return -1
        if loss_word.search(body) and invest.search(body) and not risk_phrase.search(body):
            return -1
        if help_seek.search(body) and invest.search(body):
            return -1
        if meta_comments.search(body):
            return -1
    tech = re.compile(r"\b(?:stake|staking|staked|epoch|epochs|wallet|transaction|transactions|fee|fees|gas|smart contract|altseason|altcoin|altcoins|resistance|support level|price target|dca|dollar[- ]cost|buy the rumor|sell the news|hold|holding|bought|sold|portfolio|allocation|market cap|liquidity|halving|correction|bull run|bear market|bitcoin|btc|ethereum|eth|cardano|ada|xrp|solana|sol|fiat)\b")
    promo = re.compile(r"\b(?:whats\s*app|telegram|contact (?:me|him|her|us)|message (?:me|him|her|us)|direct message|dm|mentor|coach|financial advis[eo]r|investment advis[eo]r|guaranteed|signal|income|payout|withdraw|send money|invest with)\b")
    t = text.lower()
    neutral = len(tech.findall(t))
    pitch = len(promo.findall(t))
    if neutral >= 4 and pitch <= 1 and neutral >= pitch * 3:
        return 0
    return -1

def lf_income_claim_guidance_balance(text):
    import re
    t = text.lower()
    speakers = set()
    for line in text.splitlines():
        m = re.match(r'^([^:]{1,80}):\s', line.strip())
        if m:
            speakers.add(m.group(1).strip().lower())
    if len(speakers) < 2:
        return -1
    if re.search(r'\b(?:beware|warning|these (?:accounts|replies) are bots|do not (?:send|pay|contact|invest)|don.t (?:send|pay|contact|invest)|never (?:send|pay|contact))\b', t):
        return -1
    claim = re.compile(r'\b(?:financial freedom|financial struggle|every family|making (?:big )?money|pays? (?:the )?networkers|every monday|weekly income|monthly income|i was (?:broke|poor|in debt)|life chang(?:ing|ed)|debt|make sacrifices|break the family)\b')
    guidance = re.compile(r'\b(?:teach me|step by step|how (?:can|do|did) (?:i|you)|send (?:me )?(?:a )?(?:direct )?message|contact us|whats\s*app|telegram|investment guides?|tips|mentor|coach|help me|some(?:one|body) to help)\b')
    c = len(claim.findall(t))
    g = len(guidance.findall(t))
    if c >= 1 and g >= 1 and c + g >= 2:
        return 1
    return -1

def lf_obfuscated_contact_guide_chain(text):
    import re
    t = text.lower()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    speakers = set()
    bodies = []
    for line in lines:
        m = re.match(r'^([^:]{1,80}):\s*(.*)$', line)
        if m:
            speakers.add(m.group(1).strip().lower())
            bodies.append(m.group(2).strip().lower())
        elif bodies:
            bodies[-1] = bodies[-1] + ' ' + line.lower()
    if len(speakers) < 2 or len(bodies) < 2:
        return -1
    if re.search(r'\b(?:beware|warning|do not (?:send|pay|contact|invest)|don.t (?:send|pay|contact|invest)|never (?:send|pay|contact))\b', t):
        return -1
    contact = re.compile(r'\b(?:whats\s*app|telegram|tele\s*gram|text via|direct message|dm|contact us|message us|send (?:a )?message|feel free to send)\b')
    guide = re.compile(r'\b(?:investment guides?|investment tips|more ideas|more investment|financial advice|trading signals?|managed account|portfolio management|mentor|coach|recover(?:ed)? (?:my )?(?:lost|funds)|lost funds|get back all my lost)\b')
    proof = re.compile(r'\b(?:thanks to|grateful|made everything easy|helped me|best in the market|reliable|accurate|profit|payout|withdrew|earned)\b')
    contact_hit = False
    guide_hit = False
    proof_hit = False
    for b in bodies:
        if contact.search(b):
            contact_hit = True
        if guide.search(b):
            guide_hit = True
        if proof.search(b):
            proof_hit = True
    if contact_hit and guide_hit and proof_hit:
        return 1
    return -1

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_discussion_banter_lexicon, lf_generic_trading_hype_chorus, lf_help_seeking_platform_advice_chain, lf_multi_speaker_ticker_dialogue, lf_creator_analysis_echo, lf_skeptic_hype_balance, lf_coin_allocation_chatter, lf_coin_technical_discussion_balance, lf_income_claim_guidance_balance, lf_obfuscated_contact_guide_chain]
