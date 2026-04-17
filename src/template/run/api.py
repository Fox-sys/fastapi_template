import logging

import uvicorn

from template.infrastructure.log.setup import setup_logging
from template.presentation.api.app import create_app
from template.presentation.api.settings import ApiSettings

logger = logging.getLogger(__name__)


def main() -> None:
    settings = ApiSettings()
    setup_logging(settings.LOG_LEVEL)

    logger.info(
        "Starting VideoToReals API",
        extra={"host": settings.APP_HOST, "port": settings.APP_PORT},
    )

    uvicorn.run(
        create_app(),
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=False,
        log_config=None,
    )


if __name__ == "__main__":
    main()
