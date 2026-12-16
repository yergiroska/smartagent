from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from slowapi.errors import RateLimitExceeded
from app.limiter import limiter
from app.routers import chat
from app.routers import conversations
from app.routers import upload
import os

load_dotenv()

# Orígenes permitidos para CORS, separados por comas en la variable CORS_ORIGINS.
# Ejemplo: CORS_ORIGINS=http://localhost:5173,https://smartagent.kaniels.es
# Si la variable no existe, se usa el frontend local de Vite.
cors_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]

app = FastAPI(
    title=os.getenv("APP_NAME", "SmartAgent"),
    description="Agente de IA con herramientas reales",
    version="1.0.0"
)

# Rate limit: slowapi necesita encontrar el limiter en app.state
app.state.limiter = limiter


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Has superado el límite de peticiones. Espera un poco e inténtalo de nuevo."
        },
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(conversations.router)
app.include_router(upload.router)

@app.get("/")
def root():
    return {"message": "SmartAgent API funcionando ✅"}

@app.get("/health")
def health():
    return {"status": "ok"}