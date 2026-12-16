from fastapi import FastAPI

app = FastAPI(title="Dons Watch Club API")


@app.get("/health")
def health():
    return {"status": "ok"}
