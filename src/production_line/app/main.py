from fastapi import FastAPI

app = FastAPI(title = "Production Line")

@app.get('/health')
def health() -> dict[str, str]:
    return {"status": "ok"}