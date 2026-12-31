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