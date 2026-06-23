from fastapi import APIRouter, Query
from psycopg.rows import dict_row
from app.db import get_connection
import math

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("/")
def get_movies(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    search: str | None = None,
    min_rating: float | None = None,
    sort: str = Query("popularity")
):
    offset = (page - 1) * limit

    # Safe sorting
    if sort == "rating":
        order_by = "vote_average"
    else:
        order_by = "popularity"

    conn = get_connection()
    cur = conn.cursor(row_factory=dict_row)

    count_query = """
    SELECT COUNT(*)
    FROM movies
    WHERE 1=1
    """

    count_params = []

    if search:
        count_query += " AND title ILIKE %s"
        count_params.append(f"%{search}%")

    if min_rating is not None:
        count_query += " AND vote_average >= %s"
        count_params.append(min_rating)

    cur.execute(count_query, count_params)

    total = cur.fetchone()["count"]

    query = """
    SELECT *
    FROM movies
    WHERE 1=1
    """

    params = []

    if search:
        query += " AND title ILIKE %s"
        params.append(f"%{search}%")

    if min_rating is not None:
        query += " AND vote_average >= %s"
        params.append(min_rating)

    query += f"""
    ORDER BY {order_by} DESC
    LIMIT %s OFFSET %s
    """

    params.extend([limit, offset])

    cur.execute(query, params)

    movies = cur.fetchall()

    cur.close()
    conn.close()

    return {
        "page": page,
        "limit": limit,
        "search": search,
        "min_rating": min_rating,
        "sort": sort,
        "total": total,
        "total_pages": math.ceil(total / limit),
        "data": movies
    }