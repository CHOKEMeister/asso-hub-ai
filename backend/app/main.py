from fastapi import FastAPI
from .api import auth, members, events, donations, newsletter, ai

app = FastAPI(title="AssoHub AI – Backend")

app.include_router(auth.router)
app.include_router(members.router)
app.include_router(events.router)
app.include_router(donations.router)
app.include_router(newsletter.router)
app.include_router(ai.router)

@app.get("/health")
def health(): return {"status":"ok"}
