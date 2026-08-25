from flask import (
    Blueprint,
    jsonify,
)

from sqlalchemy import text

from extensions import db


health_bp = Blueprint(
    "health",
    __name__,
)


@health_bp.route("/health")
def health():

    try:

        db.session.execute(
            text("SELECT 1")
        )

        database_status = "ok"

    except Exception:

        database_status = "error"

    status_code = (
        200
        if database_status == "ok"
        else 503
    )

    return (
        jsonify(
            {
                "status": (
                    "ok"
                    if status_code == 200
                    else "degraded"
                ),
                "database": (
                    database_status
                ),
            }
        ),
        status_code,
    )