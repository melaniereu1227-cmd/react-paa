from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return { "massage": " Hello Docker V2!" }

@app.get("/health")
def health():
    return { "status": "ok" }
