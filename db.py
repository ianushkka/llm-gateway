import os 
import psycopg 
from dotenv import load_dotenv 

load_dotenv() 

postgres_url=os.getenv("DATABASE_URL")

def save_request(owner, provider, tokens):
    with psycopg.connect(postgres_url) as conn:
        conn.execute(
            "INSERT INTO request_logs (owner, provider, tokens) VALUES (%s, %s, %s)",
            (owner, provider, tokens)
        )

def tokens_used_today(owner):
    with psycopg.connect(postgres_url) as conn:
        result = conn.execute(
            "SELECT COALESCE(SUM(tokens), 0) FROM request_logs "
            "WHERE owner = %s AND created_at >= CURRENT_DATE",
            (owner,)
        )

        row = result.fetchone()   # take that one row
        print(row)
        return row[0]             # hand back just the number