from fastapi import FastAPI
from app.db import get_connection
from app.routes.movies import router as movies_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Movie Catalog API is running"}


@app.get("/test-db")
def test_db():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT 1")

    result = cur.fetchone()

    cur.close()
    conn.close()

    return {"result": result[0]}


app.include_router(movies_router)