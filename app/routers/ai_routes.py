from fastapi import APIRouter
from app.models.request_models import QueryRequest
from app.services.ai_service import get_ai_response

router = APIRouter()

@router.get("/test")
def test():
    return {"msg": "AI route working"}
 
@router.post("/ask")
def ask_ai(request: QueryRequest):
    answer = get_ai_response(request.question)
    return {
        "status":"success",
        "data":{
            "answer": answer
            }
        }