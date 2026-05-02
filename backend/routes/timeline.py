from fastapi import APIRouter
import json, os

router = APIRouter()
KB_PATH = os.path.join(os.path.dirname(__file__), "../../data/election_data.json")
with open(KB_PATH) as f:
    KB = json.load(f)

@router.get("/")
async def get_timeline(state: str = None):
    elections = KB["elections"]
    if state:
        matches = [e for e in elections["state_assembly"].get("upcoming",[]) if e["state"].lower()==state.lower()]
        if matches:
            return {"state": state, "upcoming_elections": matches}
    return {"elections": elections, "source": "https://eci.gov.in/elections"}
