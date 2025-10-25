from fastapi import APIRouter

router = APIRouter()

@router.get("/ping")
def ping_chat():
    return {"message": "Chat endpoint activo"}
 
