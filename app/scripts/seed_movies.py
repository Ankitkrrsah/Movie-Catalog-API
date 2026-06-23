import requests
import psycopg

API_KEY = ""

conn = psycopg.connect(
    host="localhost",
    port=5433,
    dbname="movies_db",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

for page in range(1, 11):

    url = (
        f"https://api.themoviedb.org/3/movie/popular"
        f"?api_key={API_KEY}&page={page}"
    )

    response = requests.get(url)
    print(response) 
    movies = response.json()["results"]

    for movie in movies:

        cur.execute(
            """
            INSERT INTO movies
            (id,title,release_date,popularity,vote_average)
            VALUES (%s,%s,%s,%s,%s)
            ON CONFLICT (id) DO NOTHING
            """,
            (
                movie["id"],
                movie["title"],
                movie.get("release_date"),
                movie["popularity"],
                movie["vote_average"]
            )
        )

conn.commit()
cur.close()
conn.close()