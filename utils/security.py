def register_security_headers(
    app,
):

    @app.after_request
    def add_security_headers(
        response,
    ):

        # ==================================================
        # MIME SNIFFING
        # ==================================================

        response.headers[
            "X-Content-Type-Options"
        ] = "nosniff"

        # ==================================================
        # CLICKJACKING
        # ==================================================

        response.headers[
            "X-Frame-Options"
        ] = "SAMEORIGIN"

        # ==================================================
        # REFERRER
        # ==================================================

        response.headers[
            "Referrer-Policy"
        ] = (
            "strict-origin-when-cross-origin"
        )

        # ==================================================
        # BROWSER PERMISSIONS
        # ==================================================

        response.headers[
            "Permissions-Policy"
        ] = (
            "camera=(), "
            "microphone=(), "
            "geolocation=()"
        )

        # ==================================================
        # HSTS
        # Only production HTTPS.
        # ==================================================

        if not app.debug:

            response.headers[
                "Strict-Transport-Security"
            ] = (
                "max-age=31536000; "
                "includeSubDomains"
            )

        return response