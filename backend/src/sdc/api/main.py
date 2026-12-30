"""FastAPI front door for the ops console. In AWS this sits behind API Gateway (3.3)."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from sdc import __version__
from sdc.api.routes import breaks, health
from sdc.config import get_settings
from sdc.observability.logging import configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging()
    app = FastAPI(title="Settlement Desk Copilot", version=__version__)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health.router)
    app.include_router(breaks.router, prefix="/api")
    return app


app = create_app()


def run() -> None:
    import uvicorn

    uvicorn.run("sdc.api.main:app", host="127.0.0.1", port=8000, reload=True)
