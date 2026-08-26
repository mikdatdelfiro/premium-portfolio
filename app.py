import os
import sqlite3

from datetime import datetime
from pathlib import Path

import click

from dotenv import load_dotenv


# ==========================================================
# LOAD ENVIRONMENT
# ==========================================================
#
# Harus dijalankan sebelum config.py di-import agar nilai
# .env seperti SECRET_KEY, DATABASE_URL, dan SITE_URL
# sudah tersedia saat konfigurasi dibuat.
# ==========================================================

load_dotenv(
    override=True
)

# ==========================================================
# APPLICATION IMPORTS
# ==========================================================

from flask import Flask

from werkzeug.middleware.proxy_fix import ProxyFix

from config import get_config

from extensions import (
    compress,
    csrf,
    db,
    limiter,
    login_manager,
    migrate,
)


# ==========================================================
# MODELS
# ==========================================================
#
# Import model secara eksplisit agar metadata SQLAlchemy
# tersedia untuk Flask-Migrate.
# ==========================================================

from models import (
    ContactMessage,
    Experience,
    Project,
    ProjectImage,
    SiteSettings,
    Skill,
    Technology,
    User,
)


# ==========================================================
# BLUEPRINTS
# ==========================================================

from routes.admin import admin_bp
from routes.contact import contact_bp
from routes.content import content_bp
from routes.health import health_bp
from routes.main import main_bp
from routes.messages import messages_bp
from routes.projects import projects_bp
from routes.seo import seo_bp


# ==========================================================
# APPLICATION SERVICES
# ==========================================================

from routes.errors import register_error_handlers

from utils.logging_config import configure_logging
from utils.performance import register_performance_headers
from utils.security import register_security_headers
from utils.uploads import (
    configure_media,
    media_url,
)


# ==========================================================
# APPLICATION FACTORY
# ==========================================================

def create_app():

    app = Flask(
        __name__,
        instance_relative_config=True,
    )

    # ======================================================
    # CONFIGURATION
    # ======================================================

    config_class = get_config()

    app.config.from_object(
        config_class
    )

    app.config.from_object(
    config_class
    )

    environment = (
        os.environ.get(
            "FLASK_ENV",
            "development",
        )
        .strip()
        .lower()
    )

    is_production = (
        environment == "production"
    )

    # ======================================================
    # MEDIA STORAGE
    # ======================================================

    configure_media(
        app
    )

    app.add_template_global(
        media_url,
        name="media_url",
    )

    # ======================================================
    # PRODUCTION PROXY
    # ======================================================
    #
    # Render berada di belakang reverse proxy.
    #
    # ProxyFix membantu Flask mengetahui:
    # - IP visitor sebenarnya
    # - HTTPS sebenarnya
    # - hostname sebenarnya
    #
    # x_for=1 juga penting untuk rate limiter.
    # ======================================================

    if is_production:

        app.wsgi_app = ProxyFix(
            app.wsgi_app,
            x_for=1,
            x_proto=1,
            x_host=1,
        )


    # ======================================================
    # SECRET KEY
    # ======================================================

    if (
        is_production
        and not app.config.get(
            "SECRET_KEY"
        )
    ):

        raise RuntimeError(
            (
                "SECRET_KEY wajib diatur "
                "pada environment production."
            )
        )


    # Development-only fallback.
    if not app.config.get(
        "SECRET_KEY"
    ):

        app.config[
            "SECRET_KEY"
        ] = (
            "development-only-secret-key"
        )


    # ======================================================
    # DIRECTORIES
    # ======================================================

    instance_path = Path(
        app.instance_path
    )

    instance_path.mkdir(
        parents=True,
        exist_ok=True,
    )


    upload_root = Path(
        app.config[
            "UPLOAD_FOLDER"
        ]
    )

    upload_directories = (
        "projects",
        "profile",
        "documents",
    )

    for directory_name in (
        upload_directories
    ):

        (
            upload_root
            / directory_name
        ).mkdir(
            parents=True,
            exist_ok=True,
        )


    # ======================================================
    # EXTENSIONS
    # ======================================================

    db.init_app(
        app
    )

    login_manager.init_app(
        app
    )

    csrf.init_app(
        app
    )

    migrate.init_app(
        app,
        db,
    )

    limiter.init_app(
        app
    )

    compress.init_app(
        app
    )


    # ======================================================
    # BLUEPRINTS
    # ======================================================

    app.register_blueprint(
        main_bp
    )

    app.register_blueprint(
        projects_bp
    )

    app.register_blueprint(
        admin_bp
    )

    app.register_blueprint(
        content_bp
    )

    app.register_blueprint(
        contact_bp
    )

    app.register_blueprint(
        messages_bp
    )

    app.register_blueprint(
        health_bp
    )

    app.register_blueprint(
        seo_bp
    )


    # ======================================================
    # ERROR HANDLERS
    # ======================================================

    register_error_handlers(
        app
    )


    # ======================================================
    # SECURITY HEADERS
    # ======================================================

    register_security_headers(
        app
    )


    # ======================================================
    # PERFORMANCE HEADERS
    # ======================================================

    register_performance_headers(
        app
    )


    # ======================================================
    # LOGGING
    # ======================================================

    configure_logging(
        app
    )


    # ======================================================
    # LOGIN USER LOADER
    # ======================================================

    @login_manager.user_loader
    def load_user(
        user_id,
    ):

        try:

            user_id = int(
                user_id
            )

        except (
            TypeError,
            ValueError,
        ):

            return None


        return db.session.get(
            User,
            user_id,
        )


    # ======================================================
    # CLI — INIT DATABASE
    # ======================================================

    @app.cli.command(
        "init-db"
    )
    def init_db():

        if is_production:

            raise click.ClickException(
                (
                    "init-db tidak boleh digunakan "
                    "di production. Gunakan "
                    "'flask --app app db upgrade'."
                )
            )


        db.create_all()

        click.echo(
            "Database development berhasil dibuat."
        )


    # ======================================================
    # CLI — CREATE ADMIN
    # ======================================================

    @app.cli.command(
        "create-admin"
    )
    @click.option(
        "--username",
        prompt=True,
    )
    @click.option(
        "--password",
        prompt=True,
        hide_input=True,
        confirmation_prompt=True,
    )
    def create_admin(
        username,
        password,
    ):

        username = (
            username
            .strip()
        )


        if not username:

            raise click.ClickException(
                "Username tidak boleh kosong."
            )


        if len(password) < 8:

            raise click.ClickException(
                (
                    "Password minimal "
                    "8 karakter."
                )
            )


        existing_user = (
            User.query
            .filter_by(
                username=username
            )
            .first()
        )


        if existing_user:

            raise click.ClickException(
                "Username sudah digunakan."
            )


        user = User(
            username=username
        )

        user.set_password(
            password
        )


        try:

            db.session.add(
                user
            )

            db.session.commit()

        except Exception:

            db.session.rollback()

            raise


        click.echo(
            "Admin berhasil dibuat."
        )


    # ======================================================
    # CLI — SEED CONTENT
    # ======================================================

    @app.cli.command(
        "seed-content"
    )
    def seed_content():

        created_anything = False


        # ==================================================
        # SKILLS
        # ==================================================

        if Skill.query.count() == 0:

            skills = [
                Skill(
                    name="Python",
                    category="Backend",
                    level=92,
                    sort_order=1,
                ),
                Skill(
                    name="Flask",
                    category="Backend",
                    level=90,
                    sort_order=2,
                ),
                Skill(
                    name="HTML",
                    category="Frontend",
                    level=95,
                    sort_order=3,
                ),
                Skill(
                    name="CSS",
                    category="Frontend",
                    level=93,
                    sort_order=4,
                ),
                Skill(
                    name="JavaScript",
                    category="Frontend",
                    level=88,
                    sort_order=5,
                ),
                Skill(
                    name="UI / UX",
                    category="Design",
                    level=86,
                    sort_order=6,
                ),
            ]


            db.session.add_all(
                skills
            )

            created_anything = True


        # ==================================================
        # TECHNOLOGIES
        # ==================================================

        if (
            Technology.query.count()
            == 0
        ):

            technology_names = [
                "Python",
                "Flask",
                "HTML5",
                "CSS3",
                "JavaScript",
                "Git",
                "GitHub",
                "SQLite",
                "Figma",
                "VS Code",
            ]


            technologies = [
                Technology(
                    name=name,
                    sort_order=index,
                )
                for index, name
                in enumerate(
                    technology_names,
                    start=1,
                )
            ]


            db.session.add_all(
                technologies
            )

            created_anything = True


        # ==================================================
        # EXPERIENCES
        # ==================================================

        if (
            Experience.query.count()
            == 0
        ):

            experiences = [
                Experience(
                    period=(
                        "2025 — Present"
                    ),
                    role=(
                        "Creative Developer"
                    ),
                    company=(
                        "Independent"
                    ),
                    description=(
                        "Creating premium websites "
                        "and digital experiences "
                        "with a strong focus on "
                        "visual identity, interaction "
                        "and modern frontend engineering."
                    ),
                    sort_order=1,
                ),
                Experience(
                    period=(
                        "2023 — 2025"
                    ),
                    role=(
                        "Web Developer"
                    ),
                    company=(
                        "Freelance"
                    ),
                    description=(
                        "Designed and developed "
                        "responsive digital products "
                        "for personal brands, "
                        "businesses and creative "
                        "projects."
                    ),
                    sort_order=2,
                ),
                Experience(
                    period=(
                        "2022 — 2023"
                    ),
                    role=(
                        "UI / Web Designer"
                    ),
                    company=(
                        "Selected Projects"
                    ),
                    description=(
                        "Focused on interface design, "
                        "visual systems and "
                        "high-quality web presentation."
                    ),
                    sort_order=3,
                ),
            ]


            db.session.add_all(
                experiences
            )

            created_anything = True


        try:

            db.session.commit()

        except Exception:

            db.session.rollback()

            raise


        if created_anything:

            click.echo(
                "Content awal berhasil dibuat."
            )

        else:

            click.echo(
                (
                    "Content sudah tersedia. "
                    "Tidak ada data baru yang dibuat."
                )
            )


    # ======================================================
    # CLI — DATABASE BACKUP
    # ======================================================

    @app.cli.command(
        "backup-db"
    )
    def backup_db():

        backend_name = (
            db.engine.url
            .get_backend_name()
        )


        # Backup CLI ini khusus development SQLite.
        if backend_name != "sqlite":

            raise click.ClickException(
                (
                    "backup-db hanya mendukung SQLite. "
                    "Gunakan fasilitas backup PostgreSQL "
                    "untuk database production."
                )
            )


        database_filename = (
            db.engine.url.database
        )


        if not database_filename:

            raise click.ClickException(
                (
                    "Path database SQLite "
                    "tidak ditemukan."
                )
            )


        database_path = Path(
            database_filename
        ).resolve()


        if not database_path.exists():

            raise click.ClickException(
                (
                    "Database tidak ditemukan:\n"
                    f"{database_path}"
                )
            )


        backup_directory = (
            Path(app.instance_path)
            / "backups"
        )

        backup_directory.mkdir(
            parents=True,
            exist_ok=True,
        )


        timestamp = (
            datetime.now()
            .strftime(
                "%Y%m%d-%H%M%S"
            )
        )


        backup_path = (
            backup_directory
            / (
                "portfolio-"
                f"{timestamp}.db"
            )
        )


        try:

            with sqlite3.connect(
                str(database_path)
            ) as source_connection:

                with sqlite3.connect(
                    str(backup_path)
                ) as backup_connection:

                    source_connection.backup(
                        backup_connection
                    )

        except sqlite3.Error as error:

            if backup_path.exists():

                backup_path.unlink(
                    missing_ok=True
                )


            raise click.ClickException(
                (
                    "Backup database gagal:\n"
                    f"{error}"
                )
            ) from error


        click.echo(
            (
                "Database backup berhasil:\n"
                f"{backup_path}"
            )
        )


    # ======================================================
    # APPLICATION READY
    # ======================================================

    return app


# ==========================================================
# WSGI APPLICATION
# ==========================================================

app = create_app()


# ==========================================================
# DEVELOPMENT SERVER
# ==========================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
    )