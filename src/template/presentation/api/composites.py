from typing import Any, AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from presentation.api.settings import ApiSettings
from template.infrastructure import database


class DB:
    settings = database.DBSettings()

    engine = database.create_engine_from_settings(settings=settings)
    session_factory = database.create_session_factory(engine=engine)


class Api:
    settings = ApiSettings()


async def get_db_session() -> AsyncGenerator[AsyncSession]:
    async with DB.session_factory() as session:
        yield session
        await session.commit()
