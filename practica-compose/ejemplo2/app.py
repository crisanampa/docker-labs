import os, socket
import redis
from flask import Flask

app = Flask(__name__)
r = redis.Redis(host=os.environ["REDIS_HOST"], port=6379, decode_responses=True)

@app.get("/")
def index():
    visitas = r.incr("visitas")
    return {"visitas": visitas, "atendido_por": socket.gethostname()}

@app.get("/health")
def health():
    return {"status": "ok"}