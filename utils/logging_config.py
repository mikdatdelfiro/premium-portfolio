import logging

from logging.handlers import (
    RotatingFileHandler,
)

from pathlib import Path


def configure_logging(
    app,
):

    if app.debug:
        return

    log_directory = (
        Path(app.root_path)
        / "logs"
    )

    log_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    log_file = (
        log_directory
        / "portfolio.log"
    )

    file_handler = (
        RotatingFileHandler(
            log_file,
            maxBytes=2_000_000,
            backupCount=5,
            encoding="utf-8",
        )
    )

    formatter = logging.Formatter(
        (
            "%(asctime)s "
            "%(levelname)s "
            "%(name)s "
            "%(message)s"
        )
    )

    file_handler.setFormatter(
        formatter
    )

    file_handler.setLevel(
        logging.INFO
    )

    app.logger.addHandler(
        file_handler
    )

    app.logger.setLevel(
        logging.INFO
    )

    app.logger.info(
        "Portfolio application started."
    )