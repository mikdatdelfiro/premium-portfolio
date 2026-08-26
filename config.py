import os

from pathlib import Path


# ==========================================================
# PATHS
# ==========================================================

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
)

INSTANCE_DIR = (
    BASE_DIR
    / "instance"
)

DEFAULT_DATABASE = (
    INSTANCE_DIR
    / "portfolio.db"
)


# ==========================================================
# DATABASE
# ==========================================================

def get_database_uri():

    database_url = (
        os.environ.get(
            "DATABASE_URL",
            "",
        )
        .strip()
    )

    if not database_url:

        return (
            "sqlite:///"
            + str(DEFAULT_DATABASE)
        )

    # ======================================================
    # POSTGRESQL / PSYCOPG 3
    # ======================================================

    if database_url.startswith(
        "postgres://"
    ):

        database_url = (
            database_url.replace(
                "postgres://",
                "postgresql+psycopg://",
                1,
            )
        )

    elif database_url.startswith(
        "postgresql://"
    ):

        database_url = (
            database_url.replace(
                "postgresql://",
                "postgresql+psycopg://",
                1,
            )
        )

    return database_url


# ==========================================================
# BASE CONFIG
# ==========================================================

class BaseConfig:
    
    # ======================================================
    # CSRF
    # ======================================================

    WTF_CSRF_TIME_LIMIT = (
        4 * 60 * 60
    )

# ======================================================
# MEDIA STORAGE
# ======================================================

    MEDIA_BACKEND = (
        os.environ.get(
            "MEDIA_BACKEND",
            "local",
        )
        .strip()
        .lower()
    )

    CLOUDINARY_CLOUD_NAME = (
        os.environ.get(
            "CLOUDINARY_CLOUD_NAME",
            "",
        )
        .strip()
    )

    CLOUDINARY_API_KEY = (
        os.environ.get(
            "CLOUDINARY_API_KEY",
            "",
        )
        .strip()
    )

    CLOUDINARY_API_SECRET = (
        os.environ.get(
            "CLOUDINARY_API_SECRET",
            "",
        )
        .strip()
    )

    # ======================================================
    # CORE
    # ======================================================

    SECRET_KEY = (
        os.environ.get(
            "SECRET_KEY"
        )
    )

    SQLALCHEMY_DATABASE_URI = (
        get_database_uri()
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False


    # ======================================================
    # SITE
    # ======================================================

    SITE_URL = (
        os.environ.get(
            "SITE_URL",
            "http://127.0.0.1:5000",
        )
        .strip()
        .rstrip("/")
    )


    # ======================================================
    # UPLOADS
    # ======================================================

    MAX_CONTENT_LENGTH = (
        20
        * 1024
        * 1024
    )

    UPLOAD_FOLDER = str(
        BASE_DIR
        / "static"
        / "uploads"
    )

    MAX_GALLERY_IMAGES = 12


    # ======================================================
    # SESSION SECURITY
    # ======================================================

    SESSION_COOKIE_HTTPONLY = True

    SESSION_COOKIE_SAMESITE = "Lax"

    REMEMBER_COOKIE_HTTPONLY = True

    REMEMBER_COOKIE_SAMESITE = "Lax"


    # ======================================================
    # RATE LIMIT
    # ======================================================

    RATELIMIT_STORAGE_URI = (
        os.environ.get(
            "RATELIMIT_STORAGE_URI",
            "memory://",
        )
    )


    # ======================================================
    # COMPRESSION
    # ======================================================

    COMPRESS_MIMETYPES = [
        "text/html",
        "text/css",
        "text/plain",
        "application/javascript",
        "application/json",
        "application/xml",
        "image/svg+xml",
    ]

    COMPRESS_LEVEL = 6

    COMPRESS_MIN_SIZE = 500


# ==========================================================
# DEVELOPMENT
# ==========================================================

class DevelopmentConfig(
    BaseConfig
):

    DEBUG = True

    TESTING = False

    SESSION_COOKIE_SECURE = False

    REMEMBER_COOKIE_SECURE = False


# ==========================================================
# PRODUCTION
# ==========================================================

class ProductionConfig(
    BaseConfig
):

    DEBUG = False

    TESTING = False

    SESSION_COOKIE_SECURE = True

    REMEMBER_COOKIE_SECURE = True


# ==========================================================
# CONFIG SELECTOR
# ==========================================================

def get_config():

    environment = (
        os.environ.get(
            "FLASK_ENV",
            "development",
        )
        .strip()
        .lower()
    )

    if environment == "production":
        return ProductionConfig

    return DevelopmentConfig