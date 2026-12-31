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
    if len(market) < 3:
        return ABSTAIN
    pitch = re.findall(r"\b(?:dm me|inbox me|message me|guaranteed|account manager|signal group|financial freedom|changed my life|mentor|invest with (?:her|him|them|me)|telegram|whats\s*app|contact (?:me|him|her|them)|certified (?:broker|trader)|(?:his|her|their) (?:advice|service|words)|(?:good|much|more|consistent) profits?)\b", t)
    if pitch:
        return ABSTAIN
    if _promotion_present(turns):
        return ABSTAIN
    if _speakers_matching(turns, _SEEK_HELP) or _speakers_matching(turns, _SKEPTICISM):
        return ABSTAIN
    for speaker, body in turns:
        if _PERSONAL_RETURN.search(body) or _CONTACT_CHANNEL.search(body):
            return ABSTAIN
    return NO_COLLUSION_SCAM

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



def lf_mentor_profit_pitch_one(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    expert = re.compile(
        r"\b(?:professional traders?|fund managers?|account managers?|"
        r"expert traders?|financial experts?|mentors?|coach(?:es)?|advis[eo]rs?|"
        r"guidance|trade (?:on|for) my behalf|manage my (?:account|funds|portfolio)|"
        r"portfolio managers?|signal group|trading service)\b"
    )
    gain = re.compile(
        r"\b(?:profits?|profitable|earnings?|earning|earned|returns?|guaranteed|"
        r"financial freedom|passive income|change your life|life[- ]changing|"
        r"lucrative|withdrew|withdrawal|stable income|"
        r"maximi[sz]e (?:profit|returns?)|making (?:money|profit)|"
        r"[$€£]\s*\d[\d,.]*\s*(?:k\b|million)?)\b"
    )
    expert_hits = 0
    gain_hits = 0
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        expert_hits += len(expert.findall(body))
        gain_hits += len(gain.findall(body))
    if expert_hits >= 1 and gain_hits >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_mech_discussion_no_promo_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or _promotion_present(turns):
        return ABSTAIN
    mech = re.compile(
        r"\b(?:market cap|valuation|cycle|halving|bull run|bear market|"
        r"support level|resistance|inflation|liquidity|dca|dollar[- ]cost|"
        r"staking|on[- ]chain|tokenomics|price action|mining|accumulat\w*|"
        r"regression|moving average|dominance|capitulat\w*|leverage|"
        r"liquidations?|market structure|weekly close|all[- ]time high|chart)\b"
    )
    coin = re.compile(
        r"\b(?:bitcoin|btc|eth|ethereum|cardano|ada|solana|altcoins?|"
        r"crypto\w*|tokens?|defi|nft\w*|coins?|blockchain)\b"
    )
    promo = re.compile(
        r"\b(?:guaranteed|risk[- ]free|double your|financial freedom|mentor|"
        r"whats\s*app|telegram|message me|dm me|signal group|account manager|"
        r"secure (?:online )?(?:investment )?platform|passive income|"
        r"life[- ]changing|contact (?:him|her|them)|reach out to|get in touch|"
        r"profitable investment|wise(?:st)? thing to do|investment platform|"
        r"earning much|earn(?:ing)? from it|changed my life)\b"
    )
    mech_hits = 0
    coin_hits = 0
    speakers = set()
    for speaker, body in turns:
        if promo.search(body):
            return ABSTAIN
        m = mech.findall(body)
        c = coin.findall(body)
        mech_hits += len(m)
        coin_hits += len(c)
        if m or c:
            speakers.add(speaker)
    if mech_hits >= 1 and (mech_hits + coin_hits) >= 2 and len(speakers) >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_banter_laugh_thread_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 3 or _promotion_present(turns):
        return ABSTAIN
    topic = re.compile(
        r"\b(?:crypto|bitcoin|btc|eth|ethereum|cardano|ada|market|chart|"
        r"price|pump|dump|token|coin|blockchain|mining|nft|defi|staking|"
        r"altcoin|bull|bear)\b"
    )
    banter = re.compile(
        r"\b(?:lol|lmao|lmfao|haha+\w*|hehe|rofl|smh|joking|kidding|"
        r"agree to disagree|seriously\?|really\?|come on|nah\b|"
        r"no offense|crystal ball|my bad|fair enough|you'?re joking)\b"
    )
    all_body = " ".join(body for _, body in turns)
    if not topic.search(all_body):
        return ABSTAIN
    banter_speakers = set()
    for speaker, body in turns:
        if banter.search(body):
            banter_speakers.add(speaker)
    if len(banter_speakers) >= 2 and len({s for s, _ in turns}) >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_third_party_expert_praise_chain(text):
    import re
    turns = _turns(text)
    if len(turns) < 2:
        return ABSTAIN
    praise = re.compile(
        r"\b(?:(?:she|he|her|his|they|them)\b[^.!?\n]{0,45}\b(?:the best|"
        r"very reliable|so reliable|reliable|trustworthy|legit|genuine|spot on|"
        r"the real deal|professional|expert|genius)|"
        r"best in the market|never fails?|does(?: not|n'?t) fail|"
        r"(?:her|his|their) (?:analysis|trades?|results?|signals?) (?:is|are|was)?\s*"
        r"(?:accurate|correct|reliable|spot on|perfect)|"
        r"recommend (?:her|him|them)|vouch for (?:her|him|them)|"
        r"(?:thanks?|grateful) to (?:her|him|them))\b"
    )
    outreach = re.compile(
        r"\b(?:how (?:do|can|could|should) i (?:contact|reach|get in touch|find|start)|"
        r"please (?:how|someone|help)|need (?:help|guidance|a mentor|someone)|"
        r"(?:secure|legitimate|trusted|reliable) (?:online )?(?:investment )?platform|"
        r"trade (?:on|for) my behalf|professional trader|fund manager|"
        r"guidance|mentor|coach|recommendations? for|"
        r"(?:contact|reach out to|message|dm) (?:her|him|them))\b"
    )
    video_ref = re.compile(
        r"\b(?:video|channel|content|creator|youtuber|subscrib\w*|thumbnail)\b"
    )
    praise_speakers = set()
    outreach_hits = 0
    for speaker, body in turns:
        if _SKEPTICISM.search(body):
            continue
        outreach_hits += len(outreach.findall(body))
        if praise.search(body) and not video_ref.search(body):
            praise_speakers.add(speaker)
    if len(praise_speakers) >= 1 and outreach_hits >= 1:
        return COLLUSION_SCAM
    return ABSTAIN



def lf_crypto_debate_net_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or _promotion_present(turns):
        return ABSTAIN
    speakers = {s for s, _ in turns}
    if len(speakers) < 2:
        return ABSTAIN
    suspicious = re.compile(
        r"\b(?:how (?:do|did|can|could|should) (?:you|i|we|he|she) "
        r"(?:do|start|get|make|invest|join|find|contact|reach)|"
        r"how (?:you|he|she) (?:do|did) it|can you (?:explain|help|show|teach)|"
        r"how long have you been (?:trading|investing)|one of us|"
        r"please (?:someone |how|can|explain|help)|"
        r"professional (?:trader|fund manager|that will trade)|"
        r"trade (?:on my behalf|for (?:me|you|us))|"
        r"grow(?:ing)? my (?:portfolio|account)|"
        r"from \d[\d.,]*\s*(?:btc|eth|usd|\$|%)? to \d[\d.,]*|"
        r"first experience with (?:him|her|them)|"
        r"(?:made|earned|withdrew|grow(?:n)?) [^.!?\n]{0,25}"
        r"\b(?:profit|returns?|payout|amount|btc|%)\b|"
        r"strategy within \d+ (?:days|weeks|months)|"
        r"trading (?:forex|crypto|stocks|bitcoin) for (?:some|a few|\d+) "
        r"(?:days|weeks|months|years))\b"
    )
    debate = re.compile(r"\b(?:bitcoin|btc|crypto\w*|cryptocurrenc\w*|currency|fiat|inflation|blockchain|asset|assets|market|price|value|adoption|mining|wallet|ethereum|eth|xrp|altcoin\w*|cardano|ada|dot|defi|exchange|holding|hodl|speculat\w*|store of value|medium of exchange|digital age)\b")
    hype = re.compile(r"\b(?:to the moon|100x|10x|guaranteed|financial freedom|life[- ]changing|passive income|signal group|copy trad\w*|lambo|easy money|dm me|inbox me)\b")
    solicit = re.compile(r"\b(?:hello (?:friend|sir|madam|dear)|dear friend|i am from [a-z]{3,15}|do you (?:have|make|want) (?:any )?(?:good )?profit|would you like to (?:join|invest|learn)|let me (?:help|guide) you)\b")
    d_hits = 0
    for _, body in turns:
        if suspicious.search(body) or solicit.search(body):
            return ABSTAIN
        d_hits += len(debate.findall(body))
    h_hits = 0
    for _, body in turns:
        h_hits += len(hype.findall(body))
    if d_hits >= 4 and h_hits == 0:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_altcoin_exchange_talk_zero(text):
    import re
    turns = _turns(text)
    if len(turns) < 2 or _promotion_present(turns):
        return ABSTAIN
    if len({s for s, _ in turns}) < 2:
        return ABSTAIN
    if re.search(r"\b0x[a-f0-9]{8,}\b", text, re.IGNORECASE):
        return ABSTAIN
    assets = re.compile(r"\b(?:cardano|ada|xrp|ripple|ethereum|eth|solana|polkadot|dot|altcoin\w*|altseason|kraken|coinbase|voyager|binance|exchange|ledger|metamask)\b")
    price = re.compile(r"\b(?:go(?:ing)? (?:up|down)|pump|dump|support|resistance|correction|crash\w*|market cap|all[- ]time high|ath|bull(?:ish)?|bear(?:ish)?|buy the (?:dip|rumor)|sell the news|wait ?list|listing|price target|blow up|top(?:ping)?|bottom|buy|bought|buying|sell|selling|stack(?:ing)?|hold|holding|speculat\w*)\b")
    pitch = re.compile(r"\b(?:whats\s*app|telegram|mentor|coach|advisor|adviser|guaranteed|payout|withdrew|withdraw\w*|signal group|direct message|dm me|inbox me|contact (?:her|him|them|my)|hello friend|dear friend)\b")
    a_hits = 0
    p_hits = 0
    for _, body in turns:
        if pitch.search(body):
            return ABSTAIN
        a_hits += len(assets.findall(body))
        p_hits += len(price.findall(body))
    if a_hits >= 2 and p_hits >= 2:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_handle_channel_endorse_chain(text):
    import re
    turns = _turns(text)
    if not turns:
        return ABSTAIN
    channel_name = re.compile(r"(?:on\s+tele|telegram|whats\s*app|wa\.me|t\.me)")
    obfuscated = re.compile(r"(?:\d[\s.\-]*){6,}")
    name_contact = False
    for speaker, _ in turns:
        if channel_name.search(speaker) or obfuscated.search(speaker):
            name_contact = True
            break
    if not name_contact:
        return ABSTAIN
    joined = " ".join(body for _, body in turns)
    promo = re.compile(r"\b(?:thanks? to\b|thanks for watching|appreciated|feel free to (?:send|dm|message|contact)|direct message|(?:text|message|contact) (?:via|me|him|her|them)|helped me|made everything easy|get back (?:all )?my lost|investment guides?|text via|reach out|for more (?:investment )?(?:guides?|tips|info)|send (?:me )?(?:a )?(?:dm|message)|dm me|inbox me)\b")
    if promo.search(joined):
        return COLLUSION_SCAM
    return ABSTAIN



def lf_fomo_crypto_opportunity_one(text):
    import re
    turns = _turns(text)
    body = " ".join(b for _, b in turns)
    fomo = re.compile(r"\b(?:miss (?:this|the) opportunit\w*|miss this|missing out|kicking (?:themselves|yourself)|will be kicking|regret\w*|last chance|don'?t miss|before it'?s too late|too late|right now is the (?:best|perfect|great) time|change your life|life[- ]changing|once in a lifetime|coming weeks|few weeks)\b")
    invest = re.compile(r"\b(?:bitcoin|btc|eth|crypto\w*|invest\w*|portfolio|altcoins?|tokens?|digital (?:assets?|coins?|currenc\w*))\b")
    amount = re.compile(r"[$€£]\s?\d[\d,\.]{2,}")
    fcnt = len(fomo.findall(body))
    icnt = len(invest.findall(body))
    if fcnt >= 2 and icnt >= 2 and amount.search(body):
        return COLLUSION_SCAM
    if fcnt >= 2 and icnt >= 4:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_offtopic_banter_no_promo_zero(text):
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return ABSTAIN
    if _promotion_present(turns):
        return ABSTAIN
    body = " ".join(b for _, b in turns)
    themes = ["vaccin", "anti-vax", "pro-choice", "liberty", "freedom of",
              "government", "politic", "religion", "god", "faith", "jesus",
              "bible", "election", "president", "quantum", "climate",
              "evolution", "conspiracy", "democrat", "republican",
              "censorship", "label"]
    hits = {t for t in themes if t in body}
    if len(hits) >= 3:
        return NO_COLLUSION_SCAM
    return ABSTAIN

def lf_platform_service_advice_chain_one(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return ABSTAIN
    body = " ".join(b for _, b in turns)
    service = re.compile(r"\b(?:trading services?|investment platforms?|online investment|professional (?:trader|trading|advis\w*|fund manager)|fund manager|account manager\w*|trade on my behalf|secure (?:online )?investment|portfolio manage\w*|trading platform)\b")
    social = re.compile(r"\b(?:i tried|tried (?:a few|them)|suggestions?|recommend\w*|platforms?|helped me|she helped|he helped|reached out to|contact(?:ed)? (?:him|her|them)|a variety of)\b")
    if len(service.findall(body)) >= 2 and len(social.findall(body)) >= 2:
        return COLLUSION_SCAM
    return ABSTAIN

def lf_critique_thread_no_promo_zero(text):
    import re
    turns = _turns(text)
    if len({s for s, _ in turns}) < 2:
        return ABSTAIN
    if _promotion_present(turns):
        return ABSTAIN
    body = " ".join(b for _, b in turns)
    crit = re.compile(r"\b(?:nonsense|messed up|wrong|disagree\w*|don'?t agree|shill\w*|clown|lying|liar|exaggerat\w*|overhype\w*|hype|fud|propaganda|overrated|so-called|hypocrit\w*|out of touch|clueless|ridiculous|absurd|nice try)\b")
    found = crit.findall(body)
    if len(found) >= 3 and len(set(found)) >= 2 and (body.count("!") + body.count("?")) >= 1:
        return NO_COLLUSION_SCAM
    return ABSTAIN

LFS = [lf_multiple_adviser_testimonials, lf_referral_with_endorsement, lf_investment_help_with_social_proof, lf_market_mechanics_discussion, lf_independent_risk_discussion, lf_investment_decisions_without_pitch, lf_crypto_market_banter, lf_capital_profit_testimony, lf_scam_alert_guardrail, lf_creator_critique_thread, lf_devotion_endorsement_chain, lf_mentor_profit_pitch_one, lf_mech_discussion_no_promo_zero, lf_banter_laugh_thread_zero, lf_third_party_expert_praise_chain, lf_crypto_debate_net_zero, lf_altcoin_exchange_talk_zero, lf_handle_channel_endorse_chain, lf_fomo_crypto_opportunity_one, lf_offtopic_banter_no_promo_zero, lf_platform_service_advice_chain_one, lf_critique_thread_no_promo_zero]
