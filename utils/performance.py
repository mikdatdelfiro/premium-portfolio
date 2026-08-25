from flask import request


def register_performance_headers(
    app,
):

    @app.after_request
    def add_performance_headers(
        response,
    ):

        # ==================================================
        # STATIC ASSETS
        # ==================================================

        if request.path.startswith(
            "/static/"
        ):

            if app.debug:

                response.headers[
                    "Cache-Control"
                ] = (
                    "no-cache"
                )

            else:

                response.headers[
                    "Cache-Control"
                ] = (
                    "public, max-age=86400"
                )

        # ==================================================
        # HTML
        # ==================================================

        elif (
            response.mimetype
            == "text/html"
        ):

            response.headers[
                "Cache-Control"
            ] = (
                "no-cache"
            )

        return response