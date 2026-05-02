<div align="center">

<!-- Animated Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:3d7fff,100:00c6a7&height=200&section=header&text=VoteSaathi&fontSize=80&fontColor=ffffff&fontAlignY=38&desc=AI%20Election%20Assistant%20for%20India&descAlignY=58&descSize=20&animation=fadeIn" width="100%"/>

<br/>

[![Live Demo](https://img.shields.io/badge/🌐%20Live%20Demo-votesaathi.netlify.app-3d7fff?style=for-the-badge)](https://votesaathi.netlify.app)
[![API](https://img.shields.io/badge/⚡%20API-votesaathi--481h.onrender.com-00c6a7?style=for-the-badge)](https://votesaathi-481h.onrender.com/docs)
[![GitHub](https://img.shields.io/badge/📦%20GitHub-VoteSaathi-161d2e?style=for-the-badge&logo=github)](https://github.com/Ananya2306/VoteSaathi)

<br/>

[![Tests](https://img.shields.io/badge/Tests-21%20Passing-brightgreen?style=flat-square&logo=pytest)](./tests)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com)
[![Gemini](https://img.shields.io/badge/Gemini-2.0%20Flash-4285F4?style=flat-square&logo=google)](https://aistudio.google.com)
[![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)](https://python.org)
[![Render](https://img.shields.io/badge/Deployed-Render-46E3B7?style=flat-square&logo=render)](https://render.com)
[![Netlify](https://img.shields.io/badge/Frontend-Netlify-00C7B7?style=flat-square&logo=netlify)](https://netlify.com)

<br/>

> **🗳️ An AI-powered civic workflow system that converts unstructured voter queries into verified, step-by-step election guidance — grounded in official Election Commission of India data.**

<br/>

</div>

---

## 🎯 The Problem

<table>
<tr>
<td width="50%">

**India has 96.8 crore registered voters.**

Yet millions of eligible citizens — especially first-time voters — miss elections because:

- 📄 Registration processes buried in government PDFs
- ⏰ Deadlines missed due to lack of awareness  
- 😰 Lost voter IDs cause panic on election day
- 🤷 No tool guides users conversationally through civic steps

</td>
<td width="50%">

```
❌ Existing Solutions:
┌─────────────────────────────┐
│  Static websites            │
│  Long PDFs nobody reads     │  
│  Generic FAQ chatbots       │
│  No personalization         │
└─────────────────────────────┘

✅ VoteSaathi:
┌─────────────────────────────┐
│  AI-powered step-by-step    │
│  Grounded in ECI data       │
│  Context-aware responses    │
│  Works even offline (RAG)   │
└─────────────────────────────┘
```

</td>
</tr>
</table>

---

## ✨ Features

<div align="center">

| 🧠 Intent Classification | 🔄 Workflow Engine | ⚡ Eligibility Check |
|:---:|:---:|:---:|
| Detects 10 voter intents | Step-by-step guided flows | Instant age + citizenship check |

| 🌍 Context Awareness | 🔗 Knowledge Grounding | 🔙 Offline Fallback |
|:---:|:---:|:---:|
| Adapts by age, state, status | Official ECI data only | Works without AI API |

</div>

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER QUERY                           │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│              INTENT CLASSIFIER (Hybrid NLP)                 │
│   Rule-based regex (0ms) + Entity extraction (age, state)  │
│   10 intents: registration, voting, lost_id, eligibility…  │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│              KNOWLEDGE LAYER (Official ECI Data)            │
│   election_data.json ← voters.eci.gov.in ← eci.gov.in     │
│   Never hallucinates — grounded responses only             │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│           GEMINI 2.0 FLASH (AI Explanation Layer)           │
│   Context-aware · Step-by-step · Source-cited · <180 words │
│   Auto-fallback to rule-based if API unavailable           │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│         STRUCTURED RESPONSE (reply + steps + sources)       │
│         → Frontend UI (Netlify) via REST API (Render)      │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
VoteSaathi/
│
├── 🐳 Dockerfile                    ← Production deployment
├── 📋 requirements.txt              ← Python dependencies
├── 🔒 .env.example                  ← Environment template
│
├── 🗂️ backend/
│   ├── main.py                      ← FastAPI entry point
│   │
│   ├── models/
│   │   └── schemas.py               ← Pydantic request/response types
│   │
│   ├── routes/
│   │   ├── chat.py                  ← POST /api/chat/
│   │   ├── eligibility.py           ← GET  /api/eligibility/
│   │   ├── timeline.py              ← GET  /api/timeline/
│   │   └── workflow.py              ← GET  /api/workflow/{type}
│   │
│   ├── services/
│   │   ├── ai_generator.py          ← Gemini AI + fallback
│   │   └── intent_classifier.py     ← Intent detection engine
│   │
│   └── utils/
│       └── logger.py                ← Structured logging
│
├── 🗂️ data/
│   └── election_data.json           ← Official ECI knowledge base
│
├── 🗂️ frontend/
│   └── index.html                   ← Full UI (single file)
│
└── 🗂️ tests/
    └── test_api.py                  ← 21 test cases
```

---

## 🤖 AI Usage (Explicit)

This is **not a wrapper around a generic chatbot.** AI is used in 3 specific, measurable ways:

### 1️⃣ Intent Classification
```python
# 10 structured intents, ordered by priority
INTENT_RULES = [
    (IntentType.UNDERAGE_QUERY,      [r"\bi am (1[0-7])\b", ...]),
    (IntentType.VOTER_REGISTRATION,  [r"\b(register|form 6)\b", ...]),
    (IntentType.VOTING_PROCESS,      [r"\b(how to vote|evm)\b", ...]),
    (IntentType.LOST_VOTER_ID,       [r"\b(lost.*voter id)\b", ...]),
    # ... 6 more intents
]
# Returns: (intent_enum, confidence_score)
# Speed: 0ms — no API call needed
```

### 2️⃣ Knowledge-Grounded Response Generation
```python
# Every Gemini prompt is grounded in official ECI data
prompt = f"""
OFFICIAL ECI DATA: {election_data[intent]}
User Query: {query}
User Context: age={age}, state={state}

Respond step-by-step, cite voters.eci.gov.in:
"""
# Different answer for age=17 vs age=18 vs age=25
```

### 3️⃣ Evaluatable Test Set
```python
# Intent classification is tested and measurable
def test_underage_intent():
    assert classify_intent("I am 17 can I vote?")[0] == IntentType.UNDERAGE_QUERY

def test_registration_intent():
    assert classify_intent("How do I register?")[0] == IntentType.VOTER_REGISTRATION
```

---

## 🚀 Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/Ananya2306/VoteSaathi.git
cd VoteSaathi

# 2. Get FREE Gemini key (no credit card)
# https://aistudio.google.com/app/apikey

# 3. Setup environment
cp .env.example .env
# Add your GEMINI_API_KEY to .env

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run backend
cd backend
python -m uvicorn main:app --reload --port 8080

# 6. Open frontend
# Just open frontend/index.html in your browser

# 7. Run tests
cd ..
pytest tests/ -v
```

---

## 🧪 Test Results

```
tests/test_api.py::test_health                    PASSED ✅
tests/test_api.py::test_root                      PASSED ✅
tests/test_api.py::test_underage_not_eligible     PASSED ✅
tests/test_api.py::test_adult_eligible            PASSED ✅
tests/test_api.py::test_non_citizen               PASSED ✅
tests/test_api.py::test_invalid_age               PASSED ✅
tests/test_api.py::test_exactly_18                PASSED ✅
tests/test_api.py::test_registration_intent       PASSED ✅
tests/test_api.py::test_voting_intent             PASSED ✅
tests/test_api.py::test_lost_id_intent            PASSED ✅
tests/test_api.py::test_underage_intent           PASSED ✅
tests/test_api.py::test_eligibility_intent        PASSED ✅
tests/test_api.py::test_extract_age               PASSED ✅
tests/test_api.py::test_extract_state             PASSED ✅
tests/test_api.py::test_registration_workflow     PASSED ✅
tests/test_api.py::test_voting_workflow           PASSED ✅
tests/test_api.py::test_lost_id_workflow          PASSED ✅
tests/test_api.py::test_invalid_workflow          PASSED ✅
tests/test_api.py::test_timeline                  PASSED ✅
tests/test_api.py::test_empty_message             PASSED ✅
tests/test_api.py::test_chat_response             PASSED ✅

========================= 21 passed in 1.46s =========================
```

---

## 🌐 API Endpoints

```
Base URL: https://votesaathi-481h.onrender.com
Docs:     https://votesaathi-481h.onrender.com/docs
```

| Method | Endpoint | Description |
|:---:|:---|:---|
| `GET` | `/health` | Health check |
| `POST` | `/api/chat/` | Main AI chat — intent + response |
| `GET` | `/api/eligibility/?age=18` | Voter eligibility check |
| `GET` | `/api/workflow/registration` | Registration step-by-step |
| `GET` | `/api/workflow/voting` | Voting day walkthrough |
| `GET` | `/api/workflow/lost_id` | Lost voter ID guide |
| `GET` | `/api/timeline/` | Election timeline data |

### Sample Request & Response

```bash
curl -X POST https://votesaathi-481h.onrender.com/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{"message": "I just turned 18, how do I register?", "context": {"age": 18}}'
```

```json
{
  "reply": "Congratulations on turning 18! Here's how to register...",
  "intent": "voter_registration",
  "confidence": 0.9,
  "workflow_steps": [
    {"step": 1, "title": "Check Eligibility", "description": "..."},
    {"step": 2, "title": "Fill Form 6", "description": "..."}
  ],
  "sources": ["https://voters.eci.gov.in/voterregistration"],
  "quick_actions": ["What documents do I need?", "Check my eligibility"]
}
```

---

## 🔒 Security

- ✅ API keys in `.env` — never committed to git
- ✅ Input validation via Pydantic (length limits, type constraints)
- ✅ Age boundary checks (0 to 120)
- ✅ No user data stored
- ✅ CORS configured

---

## ⚡ Performance

| Operation | Speed |
|:---|:---:|
| Intent classification | ~0ms (rule-based) |
| Knowledge retrieval | ~1ms (in-memory JSON) |
| Gemini AI response | ~1.5s |
| Offline fallback | <5ms |

---

## 🇮🇳 Data Sources

All election information sourced exclusively from:

| Source | URL |
|:---|:---|
| Election Commission of India | [eci.gov.in](https://eci.gov.in) |
| National Voters Service Portal | [voters.eci.gov.in](https://voters.eci.gov.in) |
| ECI National Voter Helpline | **1950** |

---

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology |
|:---|:---|
| **Frontend** | HTML5 · CSS3 · Vanilla JS |
| **Backend** | Python 3.11 · FastAPI |
| **AI** | Google Gemini 2.0 Flash |
| **Validation** | Pydantic v2 |
| **Testing** | Pytest · HTTPX |
| **Deployment** | Render (backend) · Netlify (frontend) |
| **Version Control** | GitHub |

</div>

---

## 🔮 Future Roadmap

- [ ] Real-time polling booth locator via Google Maps API
- [ ] State-specific election schedules from ECI API
- [ ] Multilingual support (Hindi, Tamil, Telugu, Bengali)
- [ ] WhatsApp chatbot integration
- [ ] Vertex AI for inference

---

## 👩‍💻 Author

<div align="center">

**Ananya** · B.Tech AI/ML · Building civic tech with AI

[![GitHub](https://img.shields.io/badge/GitHub-Ananya2306-161d2e?style=for-the-badge&logo=github)](https://github.com/Ananya2306)

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00c6a7,100:3d7fff&height=120&section=footer&animation=fadeIn" width="100%"/>

*Made with ❤️ for every first-time voter in India*

**🗳️ Vote. Your voice matters.**

</div>
