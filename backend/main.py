from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import chat, eligibility, timeline, workflow

app = FastAPI(title="VoteSaathi API", version="1.0.0")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

app.include_router(chat.router,        prefix="/api/chat",        tags=["Chat"])
app.include_router(eligibility.router, prefix="/api/eligibility", tags=["Eligibility"])
app.include_router(timeline.router,    prefix="/api/timeline",    tags=["Timeline"])
app.include_router(workflow.router,    prefix="/api/workflow",    tags=["Workflow"])

@app.get("/")
async def root():
    return {"message": "VoteSaathi API", "version": "1.0.0", "docs": "/docs"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
