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
    turns = _turns(text)
    market_speakers = _speakers_matching(turns, _MARKET_TOPIC)
    if not _promotion_present(turns) and (
        len(market_speakers) >= 2 or
        (market_speakers and _speakers_matching(turns, _INVESTMENT_DECISION) - market_speakers)
    ):
        return NO_COLLUSION_SCAM
    return ABSTAIN





def lf_investment_decisions_without_pitch(text):
    turns = _turns(text)
    if len(_speakers_matching(turns, _INVESTMENT_DECISION)) >= 2 and not _promotion_present(turns):
        return NO_COLLUSION_SCAM
    return ABSTAIN




def lf_expert_praise_profit_echo(text):
    import re
    praise = re.compile(r"(?:(?:best|professional|expert|reliable|trusted|legit|genuine|amazing|great|top|wonderful)\s+(?:[a-z]+\s+){0,2}(?:broker|trader|mentor|coach|advis[eo]r|manager|analyst|professional|expert|platform|company|investor)|(?:she|he|they) (?:is|'s|are) (?:legit|trustworthy|genuine|the best|a professional))")
    money = re.compile(r"(?:[$€£]\s?\d[\d,]{2,}|\b\d[\d,.]*\s?k\b|\bprofits?\b|\bpayouts?\b|\bwithdrew\b|\bwithdrawal\b|\breturns?\b|\bearnings?\b|\bcapital\b|made \$|earned \$)")
    warn = re.compile(r"(?:avoid all|scam alert|beware|fake\s+[a-z]{2,14}\s+scammers|warning\b)")
    turns = []
    for line in text.splitlines():
        if ": " in line:
            sp, _, body = line.strip().partition(": ")
            if 0 < len(sp.strip()) <= 80:
                turns.append((sp.strip().casefold(), body))
                continue
        if turns and line.strip():
            turns[-1] = (turns[-1][0], turns[-1][1] + " " + line.strip())
    if not turns:
        turns = [("", text)]
    praise_sp = set()
    money_sp = set()
    for sp, body in turns:
        b = body.casefold()
        if warn.search(b):
            continue
        if praise.search(b):
            praise_sp.add(sp)
        if money.search(b):
            money_sp.add(sp)
    if praise_sp and len(money_sp) >= 2 and len(praise_sp | money_sp) >= 2:
        return 1
    return -1

def lf_anti_scam_warning_thread(text):
    import re
    warn = re.compile(r"(?:avoid all|beware|warning\b|scam alert|does not have a whats\s*app|has no whats\s*app|no whats\s*app|fake\s+[a-z]{2,14}\s+scammers|scammers?\s+in the comments|avoid\s+[^.\n]{0,30}scams?)")
    solic = re.compile(r"(?:thanks? to|grateful to|recommend|worked with|invested with|trading with|my experience with|changed my life|forever (?:in[- ]?debt|indebted|grateful|thankful)|her assistance|his assistance|her guidance|his guidance|preach about|how can i (?:get|contact)|teach me|mentor|coach|account manager|broker|signal group)")
    money = re.compile(r"(?:i|we|my account|my portfolio)[^.!?\n]{0,60}(?:made|earned|withdrew|withdrawn|got|received|grew|earning|withdraw)[^.!?\n]{0,35}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|profit|returns?|payouts?|earnings)")
    amt = re.compile(r"(?:[$€£]\s?\d[\d,]{2,}|\b\d[\d,.]*\s?k\b)")
    rev = re.compile(r"(?:profit|earn|withdraw|return|capital|gain|invest|income|payout)")
    turns = []
    for line in text.splitlines():
        if ": " in line:
            sp, _, body = line.strip().partition(": ")
            if 0 < len(sp.strip()) <= 80:
                turns.append((sp.strip().casefold(), body))
                continue
        if turns and line.strip():
            turns[-1] = (turns[-1][0], turns[-1][1] + " " + line.strip())
    if not turns:
        return -1
    warn_sp = set()
    risky = False
    for sp, body in turns:
        b = body.casefold()
        if warn.search(b):
            warn_sp.add(sp)
        elif solic.search(b) or money.search(b) or (amt.search(b) and rev.search(b)):
            risky = True
    if warn_sp and not risky:
        return 0
    return -1

def lf_lifechange_story_help_seeker(text):
    import re
    story = re.compile(r"(?:changed my (?:whole )?life|forever (?:in[- ]?debt|indebted|grateful|thankful)|preach about|financial (?:struggle|freedom|breakthrough)|break the family|single (?:father|mother)|was (?:broke|in debt)|lost everything|constant profit|in a few weeks|within (?:a|two|three|four|few) (?:weeks?|days?|months?)|startup capital|initial capital|initial investment of|life[- ]changing|my second (?:house|home)|bought my (?:first )?(?:house|car)|debt[- ]free|tested and trusted|god for giving me|i (?:made|earned) (?:over )?[$€£]\s?\d|been able to (?:withdraw|pay))")
    seek = re.compile(r"(?:how (?:can|do|did) (?:i|we) (?:get|contact|reach|find|start|begin)|can u teach me|teach me how|guide me|assist me|help me (?:trade|invest|start)|(?:need|looking for) (?:someone|somebody|a (?:mentor|coach|trader|expert|professional))|please (?:help|guide|assist|teach)|i(?:'m| am) in debt|i want (?:to learn|someone to help)|would (?:you|u) (?:help|teach|show) me|how (?:do|can) i (?:connect|message) (?:her|him|them))")
    turns = []
    for line in text.splitlines():
        if ": " in line:
            sp, _, body = line.strip().partition(": ")
            if 0 < len(sp.strip()) <= 80:
                turns.append((sp.strip().casefold(), body))
                continue
        if turns and line.strip():
            turns[-1] = (turns[-1][0], turns[-1][1] + " " + line.strip())
    if not turns:
        turns = [("", text)]
    story_sp = set()
    seek_sp = set()
    for sp, body in turns:
        b = body.casefold()
        if story.search(b):
            story_sp.add(sp)
        if seek.search(b):
            seek_sp.add(sp)
    if len(story_sp) >= 2:
        return 1
    if story_sp and (seek_sp - story_sp):
        return 1
    return -1

def lf_market_regulation_debate_balance(text):
    import re
    market = re.compile(r"(?:support level|resistance|market cap|halving|bull run|bear market|price action|all[- ]time high|inflation|interest rates?|liquidity|recession|volatility|etfs?\b|sec\b|regulat\w+|protocol|roadmap|whitepaper|staking|blockchain|correction|pullback|adoption|ecosystem|foundation|developer|dca\b|stop[- ]loss|risk management|dollar[- ]cost|tokenomics|supply|demand|chart|market cycle|consolidat\w+|breakout|fundamentals|institutional|speculative|valuation|on[- ]chain|mining|validator|allocation|portfolio)")
    debate = re.compile(r"(?:you(?:'re| are) wrong|i disagree|that(?:'s| is) (?:not|wrong|false)|your (?:analysis|logic|argument|take|reasoning)|not true|incorrect|nonsense|misleading|cherry[- ]pick|no one (?:knows|can predict)|nobody knows|time the market|agree to disagree|respectfully|evidence|prove|what do you (?:think|mean)|how do you know)")
    promo = re.compile(r"(?:whats\s*app|telegram|t\.me|dm me|message (?:me|her|him|them)|contact (?:me|her|him|them)|reach out to|text (?:me|her|him)|(?:mr|mrs|ms|dr)\.? [a-z]{3,}|mentor|coach|account manager|broker|signal group|profit of|payout|withdrew|withdrawal|invested with|trading with (?:her|him)|her assistance|his assistance|her guidance|his guidance|teach me|how can i (?:get|contact))")
    t = text.casefold()
    m = len(set(market.findall(t)))
    d = len(set(debate.findall(t)))
    p = len(set(promo.findall(t)))
    if p == 0 and m >= 3 and (m + 1.2 * d) >= 4.0:
        return 0
    return -1

def lf_creator_critique_no_solicitation(text):
    import re
    crit = re.compile(r"(?:clickbait|click bait|thumbnail|headline|your (?:video|title|channel|content)|title is|misleading|fud|agenda|sensationali[sz]\w*|low[- ]rent|propaganda|unsubscrib\w*|dislike|narrative|out of context|half the facts|honest review|shill\w*|fear[- ]monger\w*|bad journalism|biased|your take)")
    solic = re.compile(r"(?:thanks? to|grateful to|recommend|invested with|trading with (?:her|him)|my experience with|changed my life|forever (?:in[- ]?debt|indebted|grateful)|her assistance|his assistance|her guidance|his guidance|preach about|whats\s*app|telegram|t\.me|dm me|contact (?:her|him|them)|reach out to (?:her|him)|(?:mr|mrs|ms|dr)\.? [a-z]{3,}|mentor|account manager)")
    money = re.compile(r"(?:i|we|my account|my portfolio)[^.!?\n]{0,60}(?:made|earned|withdrew|got|received|grew)[^.!?\n]{0,35}(?:[$€£]\s*\d|\d[\d,.]*\s*(?:%|btc\b|k\b)|profit|returns?|payouts?)")
    t = text.casefold()
    if solic.search(t) or money.search(t):
        return -1
    if re.search(r"\d[\d\s\-]{9,}", t):
        return -1
    c = len(set(crit.findall(t)))
    if c >= 2:
        return 0
    return -1



def lf_market_mechanics_lexicon_balance(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    if _speakers_matching(turns, _REFERRAL) or _speakers_matching(turns, _CONTACT_CHANNEL):
        return -1
    if _testimonial_speakers(turns):
        return -1
    pos = re.compile(r"\b(?:support|resistance|market cap|tokenomics|roadmap|halving|"
                     r"adoption|fundamentals|institutional|staking|validators?|nodes?|"
                     r"protocol|whitepaper|governance|liquidity|correction|"
                     r"bull (?:market|run)|bear market|all[- ]time high|price (?:target|action|prediction)|"
                     r"supply|circulating|burn|ecosystem|developers?|upgrade|scalability|"
                     r"fees?|transactions?|volume|chart|technical analysis|"
                     r"eth|ethereum|cardano|ada|xrp|solana)\b")
    neg = re.compile(r"\b(?:whats\s*app|telegram|signal group|mentor|coach|"
                     r"account manager|fund manager|financial advis[eo]r|payouts?|"
                     r"guaranteed|referred|referral|earnings|profits? of|"
                     r"helped me|withdrew)\b")
    pos_hits = 0
    neg_hits = 0
    pos_speakers = set()
    for speaker, body in turns:
        pos_hits += len(pos.findall(body))
        neg_hits += len(neg.findall(body))
        if pos.search(body):
            pos_speakers.add(speaker)
    if neg_hits >= 2:
        return -1
    if len(pos_speakers) >= 2 and pos_hits >= 5 and neg_hits <= 1:
        return NO_COLLUSION_SCAM
    return -1

def lf_solicit_dm_handshake(text):
    import re
    turns = _turns(text)
    if not turns:
        return -1
    handshake = re.compile(
        r"(?:inform (?:her|him|them)\b[^.\n]{0,40}\breferred\b|"
        r"(?:tell|say to|mention to)\s+(?:her|him|them)\b[^.\n]{0,40}\b(?:i|my name)\b[^.\n]{0,20}\b(?:sent|referred)\b|"
        r"\bi referred you\b|\byou were referred\b|\bshe referred me\b|"
        r"\bmention (?:my name|that i referred|that i sent)\b|"
        r"\b(?:lets?|let's)\s+discuss\b[^.\n]{0,35}\b(?:bigger|introduce|offer|opportunit|connect|profitable)\b|"
        r"\bi have something (?:bigger|great|special)\b|"
        r"\b(?:dm|inbox|pm|private message)\s*(?:me)?\b|"
        r"\b(?:add|hit|message|text|contact|reach out to)\s+me\b[^.\n]{0,30}\b(?:telegram|whats\s*app|signal|instagram|profile|inbox|dm)\b|"
        r"\bcheck (?:out )?my (?:profile|channel|bio|page)\b|"
        r"\bkindly (?:message|contact|text|dm|inbox|reach)\b)")
    hits = 0
    for speaker, body in turns:
        if handshake.search(body):
            hits += 1
    if hits == 0:
        return -1
    context = re.compile(
        r"\b(?:trad(?:e|ing|er)|invest(?:ing|ment)?|profit|earn(?:ing|ings)?|"
        r"crypto|bitcoin|btc|portfolio|mentor|coach|advis[eo]r|signals?|"
        r"funds?|withdraw|payout|account|returns?)\b")
    ctx_hits = sum(len(context.findall(body)) for _, body in turns)
    if ctx_hits >= 2:
        return COLLUSION_SCAM
    return -1

def lf_value_macro_debate_balance(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    if _promotion_present(turns):
        return -1
    if _speakers_matching(turns, _SEEK_HELP):
        return -1
    if _speakers_matching(turns, _PERSONAL_RETURN):
        return -1
    if _speakers_matching(turns, _SKEPTICISM):
        return -1
    pos = re.compile(
        r"\b(?:fiat|inflation|dollar|currency|hedge|store of value|intrinsic|"
        r"speculation|speculative|bubble|faith|believers?|asset class|gold|"
        r"buying power|printing|monetary|valuation|overvalued|undervalued|"
        r"scarcity|utility|adoption|investors?|portfolio|long[- ]term|risk|value)\b")
    neg = re.compile(
        r"\b(?:whats\s*app|telegram|mentor|coach|referred|referral|"
        r"payout|profits? (?:of|in|from)|"
        r"(?:your|my|his|her|their|good|big|huge|quick|easy|daily|weekly|monthly) profits?|"
        r"helped me|guaranteed|dm me|message (?:her|him|me)|text (?:her|him)|"
        r"contact (?:her|him)|account manager|fund manager|scam|bots?|shill|"
        r"trade (?:for|on behalf of) (?:you|me|us)|"
        r"get started with (?:a |an )?(?:professional|expert|trader)|"
        r"(?:leave|send|share|drop)\s+(?:us\s+|me\s+)?(?:a\s+|the\s+)?link)\b")
    pos_hits = 0
    neg_hits = 0
    pos_speakers = set()
    for speaker, body in turns:
        pos_hits += len(pos.findall(body))
        neg_hits += len(neg.findall(body))
        if pos.search(body):
            pos_speakers.add(speaker)
    if neg_hits >= 1:
        return -1
    tail = text[-max(200, int(len(text) * 0.35)):].casefold()
    tail_hits = len(pos.findall(tail))
    score = pos_hits + 2 * tail_hits
    if pos_hits >= 4 and score >= 8 and len(pos_speakers) >= 2:
        return NO_COLLUSION_SCAM
    return -1

def lf_multi_speaker_profit_amounts(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return -1
    claim = re.compile(
        r"(?:(?:made|earned|earning|withdrew|withdrawn|profit(?:s)?|returns?|payouts?|gains?|income)"
        r"[^.!?\n]{0,45}(?:[$\u20ac\u00a3]\s*\d|\d[\d,.]*\s*(?:k\b|%|btc\b|dollars?\b))"
        r"|(?:[$\u20ac\u00a3]\s*\d[\d,.]*\s*k?\b|\d[\d,.]*\s*k\b)[^.!?\n]{0,40}"
        r"(?:per\s+month|monthly|per\s+week|in\s+profits?|profit|earned|withdrawn|weekly))")
    claimers = set()
    for speaker, body in turns:
        if claim.search(body):
            claimers.add(speaker)
    if len(claimers) >= 2:
        return COLLUSION_SCAM
    return -1

def lf_debate_objection_no_pitch(text):
    import re
    turns = _turns(text)
    if len(turns) < 3:
        return -1
    speakers = {s for s, _ in turns}
    if len(speakers) < 3:
        return -1
    if _promotion_present(turns):
        return -1
    if _speakers_matching(turns, _SEEK_HELP):
        return -1
    objection = re.compile(
        r"\b(?:you(?:'re| are) (?:wrong|mistaken|confused)|"
        r"that(?:'s| is) not (?:true|right|correct|what)|"
        r"i (?:disagree|doubt|don't think|do not think)|"
        r"nonsense|nobody (?:in|takes|cares)|wrong\b|incorrect|"
        r"miss(?:ing|es) the point|not how (?:it|this|that) works|"
        r"what are you talking about|no,? (?:that|it|you)|"
        r"doesn't make sense|didn't age well|"
        r"the problem with|your fundamentals|overhyped|all hype|speculative|too risky)\b")
    total = 0
    obj_speakers = set()
    for speaker, body in turns:
        found = objection.findall(body)
        total += len(found)
        if found:
            obj_speakers.add(speaker)
    if total >= 2 and len(obj_speakers) >= 2:
        return NO_COLLUSION_SCAM
    return -1



def lf_crypto_banter_no_solicit_balance(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|what'?sapp|telegram|signal group|dm me|contact (?:him|her|them|us|me)|message (?:him|her|them|me)|reach out|mentor|fund manager|financial advis[eo]r|account manager|guaranteed|good profit|made \$|earned \$|withdrew|payout|trading with|invest with|invest(?:ed|ing) (?:in|with)|professional trading|trading services|investment platform|subscribe|subscription bell)\b", t):
        return -1
    if re.search(r"\b(?:thanks to|grateful to|recommend(?:ed)?|worked with|my experience with|best in the market|very reliable|accurate analysis)\b", t):
        return -1
    if re.search(r"(?:grow|grew|growing|doubl\w+|tripl\w+)\s+(?:my|our)\s+(?:portfolio|account|investment)|\bable to grow\b|\bwith\s+(?:the\s+)?[a-z][a-z\s]{1,25}strategy\b|\bwithin\s+\d+\s*(?:weeks?|days?|months?)|\b\d{2,}x\b|\bhow to buy\b", t):
        return -1
    topic = re.compile(r"\b(?:cardano|ada|bitcoin|btc|ethereum|eth|xrp|doge|shiba|crypto|coin|token|market|cycle|bull|bear|pump|dump|wallet|exchange|coinbase|binance|kraken|ledger|market cap|support|resistance|delist|price|holding|hold)\b")
    banter = re.compile(r"\b(?:lol|lmao|haha|joke|funny|meme|bro|mate|maybe|i think|not sure|probably|yeah|exactly|true)\b|😂|😹|😅")
    if len(topic.findall(t)) >= 2 and len(banter.findall(t)) >= 1:
        return 0
    return -1

def lf_ticker_question_banter_zero(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|signal group|dm me|contact (?:him|her|them)|message (?:him|her|them|me)|reach out|mentor|fund manager|financial advis[eo]r|account manager|guaranteed|good profit|made \$|earned \$|withdrew|payout|trading with|invest with|professional trading|trading services|investment platform|subscribe|subscription bell)\b", t):
        return -1
    if re.search(r"\b(?:thanks to|grateful to|recommend(?:ed)?|worked with|my experience with|best in the market|very reliable|accurate analysis)\b", t):
        return -1
    speakers = set()
    for line in text.splitlines():
        s, sep, body = line.strip().partition(":")
        if sep and 0 < len(s.strip()) <= 80:
            speakers.add(s.strip().casefold())
    if len(speakers) < 2:
        return -1
    if not re.search(r"\b(?:ada|cardano|btc|bitcoin|eth|ethereum|xrp|doge|shiba|sol|solana|coinbase|binance|kraken|ledger|wallet|market cap|cycle|bull|bear|delist|exchange)\b", t):
        return -1
    if "?" in text or re.search(r"\b(?:lol|lmao|haha|joke|funny|same|true|right|exactly|i think|maybe|probably)\b|😂|😹|😅", t):
        return 0
    return -1

def lf_ada_cycle_community_lexicon(text):
    import re
    t = text.lower().replace("’", "'")
    if re.search(r"\b(?:whats\s*app|telegram|signal group|dm me|mentor|fund manager|financial advis[eo]r|account manager|guaranteed|good profit|payout|withdrew|trading with|invest with|professional trading|trading services|investment platform|professional trader|expert trader|successful trader|subscribe|subscription bell)\b", t):
        return -1
    if re.search(r"\b(?:thanks to|grateful to|recommend(?:ed)?|worked with|my experience with|best in the market|very reliable|accurate analysis)\b", t):
        return -1
    hits = re.findall(r"\b(?:ada|cardano|cycle|eth|ethereum|btc|bitcoin|bull|bear|wallet|market cap|coinbase|kraken|delist|holding|hold|pump|dump|just|maybe|said|saying|watch|bro|lol|same|true|joke|funny)\b", t)
    if len(set(hits)) >= 3:
        return 0
    return -1



def lf_testimonial_solicit_balance(text):
    import re
    body = _HTML_BREAK.sub(" ", text).casefold()
    if len(body) < 600:
        return ABSTAIN
    promo = ["thanks to", "grateful to", "helped me", "helped my", "never thought", "worked for me",
             "made everything easy", "recovered my", "get back my lost", "withdrew", "payout", "paid out",
             "legit", "trustworthy", "genuine", "recommend", "professional trader", "fund manager",
             "account manager", "trading services", "investment platform", "signals", "mentor", "coach",
             "financial freedom", "passive income", "direct message", "reach out to", "get in touch",
             "contact him", "contact her", "contact them", "best trader", "expert trader", "good profit",
             "made profit", "invest with", "trade with", "trading with", "help of a good trader",
             "secure online investment", "make big money", "withdraw my", "investment guides"]
    counter = ["scam", "scammer", "fake", "beware", "warning", "avoid", "do not send", "don't send",
               "never send", "bot", "bots", "ponzi", "fraud", "stole", "stolen", "be careful",
               "not financial advice", "lose money", "lost money", "gambling", "too good to be true",
               "reported", "police", "joke", "bull market", "bear market", "support level",
               "resistance", "price target", "market cap", "inflation", "stop loss", "risk management",
               "buy and hold", "dca", "halving"]
    pat_p = re.compile(r"\b(?:" + "|".join(re.escape(p) for p in promo) + r")\b")
    pat_c = re.compile(r"\b(?:" + "|".join(re.escape(p) for p in counter) + r")\b")
    cut = int(len(body) * 0.6)
    head, tail = body[:cut], body[cut:]
    hp = len(pat_p.findall(head))
    hc = len(pat_c.findall(head))
    tp = len(pat_p.findall(tail))
    tc = len(pat_c.findall(tail))
    total_p = hp + tp
    total_c = hc + tc
    if total_p < 5:
        return ABSTAIN
    if total_p <= 1.5 * total_c:
        return ABSTAIN
    score = (hp - hc) + 2 * (tp - tc)
    if score >= 4:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_telegram_handle_testimonial(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    chan = re.compile(r"\b(?:on\s+tele(?:gram)?|telegram|via\s+whats\s*app|whats\s*app|dm\s+me|direct\s+message|text\s+me\s+on)\b")
    testi = re.compile(
        r"\b(?:never\s+thought\s+(?:this|it)\s+(?:was|is)\s+real|until\s+i\s+met"
        r"|thanks\s+to\s+[a-z0-9_]{3,}|made\s+everything\s+easy|made\s+(?:me|us|my\s+family)"
        r"|helped\s+me\s+(?:get\s+back|recover|regain|earn|make)"
        r"|get\s+back\s+(?:all\s+)?(?:of\s+)?my\s+lost|regain\s+(?:all\s+)?(?:of\s+)?(?:my\s+)?lost"
        r"|send\s+(?:a\s+)?direct\s+message|more\s+investment\s+(?:guides|tips|advice)"
        r"|investment\s+guides\s+and\s+tips)\b"
    )
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        if testi.search(body) and (chan.search(speaker) or chan.search(body)):
            return COLLUSION_SCAM
    return ABSTAIN

def lf_multispeaker_pitch_balance(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    pitch = re.compile(
        r"\b(?:forex(?:\s+trading)?|lucrative|profitab\w+|wisest\s+thing|best\s+investment"
        r"|best\s+(?:way|place|platform)\s+(?:to\s+)?(?:invest|trade|investing|trading)"
        r"|guaranteed\s+(?:profit|returns?|income)|steady\s+income|financial\s+freedom"
        r"|change\s+your\s+life|double\s+your|big\s+money|professional\s+(?:trader|trading)"
        r"|expert\s+(?:trader|trading)|trading\s+signals|good\s+profit|make\s+money|making\s+money"
        r"|invest\s+now|start\s+investing|wise\s+(?:decision|thing|choice))\b"
    )
    caution = re.compile(
        r"\b(?:scam\w*|fake|beware|warning|avoid|risky|gambling|lose\s+money|lost\s+my"
        r"|not\s+financial\s+advice|too\s+good\s+to\s+be\s+true|bear\s+market|support\s+level"
        r"|resistance|price\s+target|market\s+cap|inflation|interest\s+rates?|recession"
        r"|volatility|halving|stop\s+loss|buy\s+and\s+hold|dca|bot|bots)\b"
    )
    promoters = set()
    pitch_hits = 0
    caution_hits = 0
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            caution_hits += 2
            continue
        hits = len(pitch.findall(body))
        if hits:
            promoters.add(speaker)
            pitch_hits += hits
        caution_hits += len(caution.findall(body))
    if len(promoters) >= 2 and pitch_hits >= 3 and pitch_hits > caution_hits:
        return COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_investment_decisions_without_pitch, lf_expert_praise_profit_echo, lf_anti_scam_warning_thread, lf_lifechange_story_help_seeker, lf_market_regulation_debate_balance, lf_creator_critique_no_solicitation, lf_market_mechanics_lexicon_balance, lf_solicit_dm_handshake, lf_value_macro_debate_balance, lf_multi_speaker_profit_amounts, lf_debate_objection_no_pitch, lf_crypto_banter_no_solicit_balance, lf_ticker_question_banter_zero, lf_ada_cycle_community_lexicon, lf_testimonial_solicit_balance, lf_telegram_handle_testimonial, lf_multispeaker_pitch_balance]
