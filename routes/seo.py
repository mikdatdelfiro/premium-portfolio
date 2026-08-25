from flask import (
    Blueprint,
    Response,
    current_app,
    render_template,
    request,
)

from models.project import Project


# ==========================================================
# BLUEPRINT
# ==========================================================

seo_bp = Blueprint(
    "seo",
    __name__,
)


# ==========================================================
# SITE URL
# ==========================================================

def get_site_url():

    configured_url = (
        current_app.config.get(
            "SITE_URL",
            "",
        )
        or ""
    )

    configured_url = (
        configured_url
        .strip()
        .rstrip("/")
    )

    if configured_url:
        return configured_url

    return (
        request.url_root
        .rstrip("/")
    )


# ==========================================================
# ROBOTS.TXT
# ==========================================================

@seo_bp.route(
    "/robots.txt"
)
def robots():

    site_url = (
        get_site_url()
    )

    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n"
        "\n"
        f"Sitemap: {site_url}/sitemap.xml\n"
    )

    return Response(
        content,
        mimetype="text/plain",
    )


# ==========================================================
# SITEMAP.XML
# ==========================================================

@seo_bp.route(
    "/sitemap.xml"
)
def sitemap():

    projects = (
        Project.query
        .filter_by(
            published=True
        )
        .order_by(
            Project.updated_at.desc()
        )
        .all()
    )

    site_url = (
        get_site_url()
    )

    xml_content = (
        render_template(
            "seo/sitemap.xml",
            projects=projects,
            site_url=site_url,
        )
    )

    return Response(
        xml_content,
        mimetype="application/xml",
    )