from fastapi import FastAPI
from sqlalchemy import text
from app.database.connection import engine

app = FastAPI(
    title="MinhaLoja API",
    description="API de gerenciamento de pedidos e pagamentos.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Bem-vindo à API MinhaLoja!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/health/database")
def database_health_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "database": "connected"
    }