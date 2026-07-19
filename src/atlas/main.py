from contextlib import asynccontextmanager

from fastapi import FastAPI

from atlas.api import router
from atlas.config import settings
from atlas.database import build_engine, build_session_factory, init_database


def create_app(database_url: str | None = None) -> FastAPI:
    engine = build_engine(database_url or settings.database_url)

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        init_database(engine)
        yield
        engine.dispose()

    application = FastAPI(
        title="Projeto Atlas",
        description="API didática para Engenharia de Qualidade Orientada por Dados.",
        version="0.1.0",
        lifespan=lifespan,
    )
    application.state.engine = engine
    application.state.session_factory = build_session_factory(engine)
    application.include_router(router)
    return application


app = create_app()
