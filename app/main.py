from fastapi import FastAPI

from app.api.routes.players import router as players_router
from app.api.routes.history import router as history_router
from app.api.routes.stats import router as stats_router


app = FastAPI(
    title="Riot Backend API",
    version="1.0.0",
)

app.include_router(players_router)
app.include_router(history_router)
app.include_router(stats_router)


@app.get("/healthz", tags=["Health"])
async def healthz():
    return {"status": "ok"}