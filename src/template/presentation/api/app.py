from fastapi import FastAPI

from template.presentation.api.router import main_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="VideoToReals API",
        version="0.1.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
    )

    app.include_router(main_router, prefix="/api")

    return app
