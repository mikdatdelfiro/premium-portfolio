from flask import (
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from flask_login import (
    current_user,
)

from flask_wtf.csrf import (
    CSRFError,
)

from extensions import db


def register_error_handlers(
    app,
):

    # ======================================================
    # CSRF ERROR
    # ======================================================

    @app.errorhandler(
        CSRFError
    )
    def csrf_error(
        error,
    ):

        flash(
            (
                "Sesi formulir telah kedaluwarsa. "
                "Silakan coba kembali."
            ),
            "error",
        )

        # Contact form
        if request.path.startswith(
            "/contact"
        ):

            return redirect(
                url_for(
                    "main.home",
                    _anchor="contact",
                )
            )

        # Admin
        if request.path.startswith(
            "/admin"
        ):

            if current_user.is_authenticated:

                return redirect(
                    url_for(
                        "admin.dashboard"
                    )
                )

            return redirect(
                url_for(
                    "admin.login"
                )
            )

        return redirect(
            url_for(
                "main.home"
            )
        )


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