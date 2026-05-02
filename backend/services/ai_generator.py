"""
AI Response Generator - Google Gemini 2.0 Flash (FREE)
Get key at: https://aistudio.google.com/app/apikey
Auto-falls back to rule-based responses if API unavailable.
"""
import os, json
from typing import Optional
from models.schemas import IntentType, UserContext
from utils.logger import setup_logger

logger = setup_logger(__name__)

KB_PATH = os.path.join(os.path.dirname(__file__), "../../data/election_data.json")
with open(KB_PATH, "r") as f:
    KB = json.load(f)

# Load env
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), "../../../.env"))

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
gemini_client  = None

if GEMINI_API_KEY and GEMINI_API_KEY != "PASTE_YOUR_NEW_KEY_HERE":
    try:
        from google import genai
        from google.genai import types as gt
        gemini_client = genai.Client(api_key=GEMINI_API_KEY)
        logger.info("Gemini ready")
    except Exception as e:
        logger.warning(f"Gemini init failed: {e}")
else:
    logger.warning("No Gemini key — using fallback responses")

MODEL = "gemini-2.0-flash"

SYSTEM = """You are VoteSaathi, an AI Election Assistant for India.
RULES: Use ONLY the ECI data given. Never invent facts. Number steps clearly.
Always cite voters.eci.gov.in or eci.gov.in. If user is under 18 say they cannot vote yet.
No political opinions. Max 180 words. End with helpline 1950 when relevant."""

def _ctx(intent):
    m = {
        IntentType.VOTER_REGISTRATION: KB["voter_registration"],
        IntentType.VOTING_PROCESS:     KB["voting_process"],
        IntentType.LOST_VOTER_ID:      KB["lost_voter_id"],
        IntentType.ELECTION_TIMELINE:  KB["elections"],
        IntentType.CHECK_ELIGIBILITY:  KB["voter_registration"]["eligibility"],
        IntentType.UNDERAGE_QUERY:     KB["voter_registration"]["eligibility"],
        IntentType.CHECK_REGISTRATION: KB["faqs"],
        IntentType.NAME_NOT_IN_ROLL:   KB["faqs"],
        IntentType.GENERAL_FAQ:        KB["faqs"],
    }
    return json.dumps(m.get(intent, KB["faqs"]), indent=2)

def generate_ai_response(query, intent, user_context=None, conversation_history=[]):
    extra = ""
    if user_context:
        if user_context.age:   extra += f"\nUser age: {user_context.age}"
        if user_context.state: extra += f"\nUser state: {user_context.state}"

    prompt = f"""{SYSTEM}

--- OFFICIAL ECI DATA ---
{_ctx(intent)}
-------------------------
Query: {query}{extra}
Intent: {intent.value}

Step-by-step response:"""

    if gemini_client:
        try:
            from google.genai import types as gt
            history = []
            for h in conversation_history[-6:]:
                role = "user" if h.get("role") == "user" else "model"
                history.append(gt.Content(role=role, parts=[gt.Part(text=h.get("content",""))]))
            history.append(gt.Content(role="user", parts=[gt.Part(text=prompt)]))
            r = gemini_client.models.generate_content(
                model=MODEL, contents=history,
                config=gt.GenerateContentConfig(max_output_tokens=500, temperature=0.3)
            )
            return _pack(r.text.strip(), intent)
        except Exception as e:
            logger.error(f"Gemini error: {e}")

    return _fallback(intent)

def _pack(reply, intent):
    return {
        "reply": reply, "intent": intent.value,
        "workflow_steps": _steps(intent),
        "sources": _sources(intent),
        "quick_actions": _actions(intent),
    }

def _actions(intent):
    return {
        IntentType.VOTER_REGISTRATION: ["What documents do I need?","Check my eligibility","Find nearest ERO office"],
        IntentType.VOTING_PROCESS:     ["Find my polling booth","What IDs can I use?","What is an EVM?"],
        IntentType.LOST_VOTER_ID:      ["Download e-EPIC online","Apply for duplicate","See alternate IDs"],
        IntentType.CHECK_ELIGIBILITY:  ["Start registration","What documents do I need?","Check voter list"],
        IntentType.UNDERAGE_QUERY:     ["When can I register?","What documents needed?","How does election work?"],
        IntentType.ELECTION_TIMELINE:  ["How do I register?","What is voting process?","Find my booth"],
    }.get(intent, ["Tell me more","Start over","Call helpline 1950"])

def _sources(intent):
    return {
        IntentType.VOTER_REGISTRATION: ["https://voters.eci.gov.in/voterregistration","https://eci.gov.in"],
        IntentType.VOTING_PROCESS:     ["https://eci.gov.in"],
        IntentType.LOST_VOTER_ID:      ["https://voters.eci.gov.in"],
        IntentType.ELECTION_TIMELINE:  ["https://eci.gov.in/elections"],
        IntentType.FIND_BOOTH:         ["https://voters.eci.gov.in"],
        IntentType.CHECK_ELIGIBILITY:  ["https://voters.eci.gov.in"],
        IntentType.UNDERAGE_QUERY:     ["https://voters.eci.gov.in"],
    }.get(intent, ["https://voters.eci.gov.in","https://eci.gov.in"])

def _steps(intent):
    if intent == IntentType.VOTER_REGISTRATION: return KB["voter_registration"]["steps"]
    if intent == IntentType.VOTING_PROCESS:     return KB["voting_process"]["steps"]
    if intent == IntentType.LOST_VOTER_ID:      return KB["lost_voter_id"]["immediate_steps"]
    return None

def _fallback(intent):
    msgs = {
        IntentType.VOTER_REGISTRATION: (
            "To register as a voter in India:\n"
            "1. Confirm you are 18+ and an Indian citizen\n"
            "2. Fill Form 6 at voters.eci.gov.in\n"
            "3. Upload age proof, address proof, passport photo\n"
            "4. BLO will verify your application in 30-45 days\n"
            "5. Download your e-EPIC once approved\n\n"
            "📞 Helpline: 1950 | 🔗 voters.eci.gov.in"
        ),
        IntentType.VOTING_PROCESS: (
            "On election day:\n"
            "1. Find your booth at voters.eci.gov.in\n"
            "2. Carry Voter ID or any approved ID (Aadhaar, PAN, Passport)\n"
            "3. Go between 7:00 AM and 6:00 PM\n"
            "4. Get verified by the polling officer\n"
            "5. Indelible ink on left index finger\n"
            "6. Press your candidate button on EVM\n\n"
            "📞 Helpline: 1950"
        ),
        IntentType.CHECK_ELIGIBILITY: (
            "You are eligible to vote if:\n"
            "✅ You are 18 years or older\n"
            "✅ You are an Indian citizen\n"
            "✅ You are an ordinary resident of the constituency\n\n"
            "Register at voters.eci.gov.in | 📞 1950"
        ),
        IntentType.UNDERAGE_QUERY: (
            "You must be 18 years old to vote in India.\n"
            "Qualifying date is January 1st of the enrollment year.\n\n"
            "Once you turn 18:\n"
            "1. Visit voters.eci.gov.in\n"
            "2. Fill Form 6\n"
            "3. Upload documents and wait for verification\n\n"
            "📞 Helpline: 1950"
        ),
        IntentType.LOST_VOTER_ID: (
            "Lost your Voter ID? Do not panic:\n"
            "1. You can STILL vote with 12 alternate IDs\n"
            "   Aadhaar, Passport, Driving License, PAN Card, etc.\n"
            "2. Download e-EPIC at voters.eci.gov.in\n"
            "3. Apply for duplicate via Form 002 after election\n\n"
            "📞 Helpline: 1950"
        ),
        IntentType.ELECTION_TIMELINE: (
            "Indian Election Timeline:\n"
            "• Lok Sabha: Every 5 years, last April-June 2024, next 2029\n"
            "• State Assembly: Every 5 years per state\n"
            "• Registration deadline: about 30 days before election\n\n"
            "Schedules: eci.gov.in/elections | 📞 1950"
        ),
        IntentType.FIND_BOOTH: (
            "To find your polling booth:\n"
            "1. Visit voters.eci.gov.in\n"
            "2. Click Know Your Polling Station\n"
            "3. Enter your name or EPIC number\n\n"
            "📞 Helpline: 1950"
        ),
        IntentType.CHECK_REGISTRATION: (
            "To check registration:\n"
            "1. Go to voters.eci.gov.in\n"
            "2. Click Search in Electoral Roll\n"
            "3. Enter name, state, district\n\n"
            "Not registered? Fill Form 6 now. | 📞 1950"
        ),
    }
    reply = msgs.get(intent, "Please visit voters.eci.gov.in or call ECI helpline 1950.")
    return _pack(reply, intent)
