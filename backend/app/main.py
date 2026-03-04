from fastapi import FastAPI
from app.api.v1.endpoints import recommendations, users
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Media Discovery API", version="0.1.0")

# Configuración de CORS para conectar con tu React en el puerto 5173
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusión de rutas
app.include_router(recommendations.router, prefix="/api/v1/recommend", tags=["recommendations"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Media Discovery Recommender API"}