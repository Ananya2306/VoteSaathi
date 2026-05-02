import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../backend"))

import pytest
from fastapi.testclient import TestClient
from main import app
from services.intent_classifier import classify_intent, extract_entities
from models.schemas import IntentType

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "healthy"

def test_root():
    assert client.get("/").status_code == 200

def test_underage_not_eligible():
    assert client.get("/api/eligibility/?age=16&is_citizen=true").json()["eligible"] == False

def test_adult_eligible():
    assert client.get("/api/eligibility/?age=22&is_citizen=true").json()["eligible"] == True

def test_non_citizen():
    assert client.get("/api/eligibility/?age=25&is_citizen=false").json()["eligible"] == False

def test_invalid_age():
    assert client.get("/api/eligibility/?age=-5&is_citizen=true").json()["eligible"] == False

def test_exactly_18():
    assert client.get("/api/eligibility/?age=18&is_citizen=true").json()["eligible"] == True

def test_registration_intent():
    assert classify_intent("How do I register to vote?")[0] == IntentType.VOTER_REGISTRATION

def test_voting_intent():
    assert classify_intent("What is the voting process on election day?")[0] == IntentType.VOTING_PROCESS

def test_lost_id_intent():
    assert classify_intent("I lost my voter ID card")[0] == IntentType.LOST_VOTER_ID

def test_underage_intent():
    assert classify_intent("I am 17 can I vote?")[0] == IntentType.UNDERAGE_QUERY

def test_eligibility_intent():
    assert classify_intent("Am I eligible to vote?")[0] == IntentType.CHECK_ELIGIBILITY

def test_extract_age():
    assert extract_entities("I am 20 years old").get("age") == 20

def test_extract_state():
    assert "Maharashtra" in extract_entities("I live in Maharashtra").get("state","")

def test_registration_workflow():
    r = client.get("/api/workflow/registration")
    assert r.status_code == 200 and len(r.json()["steps"]) > 0

def test_voting_workflow():
    r = client.get("/api/workflow/voting")
    assert r.status_code == 200 and "voting_hours" in r.json()

def test_lost_id_workflow():
    assert client.get("/api/workflow/lost_id").status_code == 200

def test_invalid_workflow():
    assert client.get("/api/workflow/invalid").status_code == 400

def test_timeline():
    assert "elections" in client.get("/api/timeline/").json()

def test_empty_message():
    assert client.post("/api/chat/", json={"message": "  "}).status_code == 400

def test_chat_response():
    r = client.post("/api/chat/", json={"message": "How do I register to vote?"})
    assert r.status_code == 200 and r.json()["intent"] == "voter_registration"
