from flask import (
    Blueprint,
    render_template,
)

from extensions import db


errors_bp = Blueprint(
    "errors",
    __name__,
)


def register_error_handlers(
    app,
):

    # ======================================================
    # 404
    # ======================================================

    @app.errorhandler(404)
    def not_found(
        error,
    ):

        return (
            render_template(
                "errors/404.html"
            ),
            404,
        )

    # ======================================================
    # 413
    # ======================================================

    @app.errorhandler(413)
    def request_too_large(
        error,
    ):

        return (
            render_template(
                "errors/413.html"
            ),
            413,
        )

    # ======================================================
    # 429
    # ======================================================

    @app.errorhandler(429)
    def too_many_requests(
        error,
    ):

        return (
            render_template(
                "errors/429.html"
            ),
            429,
        )

    # ======================================================
    # 500
    # ======================================================

    @app.errorhandler(500)
    def internal_server_error(
        error,
    ):

        db.session.rollback()

        return (
            render_template(
                "errors/500.html"
            ),
            500,
        )