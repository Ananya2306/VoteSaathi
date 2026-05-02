from fastapi import APIRouter, HTTPException
import json, os

router = APIRouter()
KB_PATH = os.path.join(os.path.dirname(__file__), "../../data/election_data.json")
with open(KB_PATH) as f:
    KB = json.load(f)

@router.get("/{workflow_type}")
async def get_workflow(workflow_type: str):
    if workflow_type not in ["registration","voting","lost_id"]:
        raise HTTPException(status_code=400, detail="Choose from: registration, voting, lost_id")
    if workflow_type == "registration":
        return {"workflow_type":"registration","title":"Voter Registration Guide",
                "total_steps":len(KB["voter_registration"]["steps"]),
                "steps":KB["voter_registration"]["steps"],
                "documents_required":KB["voter_registration"]["documents_required"],
                "official_source":KB["voter_registration"]["official_link"],"helpline":"1950"}
    if workflow_type == "voting":
        return {"workflow_type":"voting","title":"How to Vote on Election Day",
                "total_steps":len(KB["voting_process"]["steps"]),
                "steps":KB["voting_process"]["steps"],
                "voting_hours":KB["voting_process"]["voting_hours"],
                "alternative_ids":KB["voting_process"]["alternative_ids"],
                "official_source":"https://eci.gov.in","helpline":"1950"}
    if workflow_type == "lost_id":
        return {"workflow_type":"lost_id","title":"Lost Voter ID What to Do",
                "total_steps":len(KB["lost_voter_id"]["immediate_steps"]),
                "steps":KB["lost_voter_id"]["immediate_steps"],
                "official_source":"https://voters.eci.gov.in","helpline":"1950"}
