from fastapi import FastAPI

from app import __version__
from app.api.routes.health import router as health_router

app = FastAPI(title="ISIL", version=__version__)
app.include_router(health_router)


@app.get("/")
def root():
    return {"status": "ISIL running"}
