import re
from typing import Tuple
from models.schemas import IntentType
from utils.logger import setup_logger

logger = setup_logger(__name__)

INTENT_RULES = [
    (IntentType.UNDERAGE_QUERY, [
        r"\bi am (1[0-7])\b",
        r"\bi.m (1[0-7])\b",
        r"\b(17|16|15|14|13|under 18|not 18 yet)\b.*\b(vote|voter|eligible)\b",
    ]),
    (IntentType.VOTER_REGISTRATION, [
        r"\b(register|registration|enroll|sign up|form 6|new voter|first time voter)\b",
        r"\b(just turned 18|became 18)\b",
    ]),
    (IntentType.CHECK_ELIGIBILITY, [
        r"\b(eligible|eligibility|can i vote|am i eligible|qualify)\b",
        r"\b(age.*vote|vote.*age|18.*vote)\b",
    ]),
    (IntentType.VOTING_PROCESS, [
        r"\b(how to vote|voting process|voting day|evm|polling booth|cast vote)\b",
    ]),
    (IntentType.LOST_VOTER_ID, [
        r"\b(lost|misplaced|stolen|can.t find).*\b(voter id|epic|voter card)\b",
        r"\b(voter id|epic|voter card).*\b(lost|misplaced|stolen)\b",
        r"\b(duplicate voter|replacement card)\b",
    ]),
    (IntentType.ELECTION_TIMELINE, [
        r"\b(election date|when.*election|timeline|schedule|upcoming election)\b",
        r"\b(registration deadline|last date)\b",
    ]),
    (IntentType.FIND_BOOTH, [
        r"\b(find.*booth|polling station|where.*vote|locate.*booth|my booth)\b",
    ]),
    (IntentType.CHECK_REGISTRATION, [
        r"\b(check.*registered|am i registered|my name.*list|electoral roll|voter list)\b",
    ]),
    (IntentType.NAME_NOT_IN_ROLL, [
        r"\b(name.*not.*list|not.*electoral roll|name.*missing|deleted.*voter)\b",
    ]),
]

def classify_intent(query: str) -> Tuple[IntentType, float]:
    q = query.lower().strip()
    for intent, patterns in INTENT_RULES:
        for pattern in patterns:
            if re.search(pattern, q):
                return intent, 0.90
    return IntentType.GENERAL_FAQ, 0.50

def extract_entities(query: str) -> dict:
    entities = {}
    q = query.lower()
    age_match = re.search(r"\bi am (\d+)|i.m (\d+)|(\d+) years old|aged (\d+)", q)
    if age_match:
        val = next(g for g in age_match.groups() if g is not None)
        entities["age"] = int(val)
    states = [
        "andhra pradesh","arunachal pradesh","assam","bihar","chhattisgarh",
        "goa","gujarat","haryana","himachal pradesh","jharkhand","karnataka",
        "kerala","madhya pradesh","maharashtra","manipur","meghalaya","mizoram",
        "nagaland","odisha","punjab","rajasthan","sikkim","tamil nadu",
        "telangana","tripura","uttar pradesh","uttarakhand","west bengal",
        "delhi","jammu","kashmir","ladakh"
    ]
    for state in states:
        if state in q:
            entities["state"] = state.title()
            break
    return entities
