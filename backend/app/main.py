from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="BP Hello Backend")

# Para que el frontend pueda llamar sin problema
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en prod: tu dominio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/hello")
def hello():
    return {"message": "hello from backend"}
