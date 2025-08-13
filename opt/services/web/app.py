from flask import Flask
import os
import redis
import psycopg2

app = Flask(__name__)

r = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379)

def get_db_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME", "labdb"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
        host=os.getenv("DB_HOST", "localhost"),
    )

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT message FROM greetings LIMIT 1;")
    greeting = cur.fetchone()[0]
    cur.close()
    conn.close()
    r.incr('hits')
    return f"{greeting}. Visits: {r.get('hits').decode()}"

if __name__ == '__main__':
    app.run(host='0.0.0.0')
    