from fastapi import FastAPI

app = FastAPI(title="OK_Chat API")

@app.get("/")
def home():
    return {"message": "Servidor OK_Chat funcionando correctamente 🚀"}
 
