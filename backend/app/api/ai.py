from fastapi import APIRouter, Depends
from pydantic import BaseModel
from ..ai.rag import SimpleRAG
from .auth import require_auth

router = APIRouter(prefix="/ai", tags=["ai"])

DOCS = [
    "Statuts de l'association : l'AG annuelle se tient en juin.",
    "Les adhésions sont ouvertes toute l'année, tarif 25€ étudiant.",
    "La location de salle est possible sur demande écrite au bureau.",
    "Les bénévoles photo couvrent les événements sportifs du week-end."
]
rag = SimpleRAG(DOCS)

class AskIn(BaseModel):
    query: str

@router.post("/ask")
def ask(data: AskIn, user_id: int = Depends(require_auth)):
    res = rag.ask(data.query)
    return {"answer": f"Réponse basée sur: {res['context']}", "similarity": res["similarity"]}
