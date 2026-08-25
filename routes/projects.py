from flask import (
    Blueprint,
    render_template,
    abort,
)

from models.project import Project
from services.site import get_profile

projects_bp = Blueprint(
    "projects",
    __name__,
    url_prefix="/project",
)


@projects_bp.route("/<slug>")
def detail(slug):

    project = (
        Project.query
        .filter_by(
            slug=slug,
            published=True,
        )
        .first()
    )

    if project is None:
        abort(404)

    projects = (
        Project.query
        .filter_by(
            published=True
        )
        .order_by(
            Project.sort_order.asc(),
            Project.id.asc(),
        )
        .all()
    )

    if not projects:
        abort(404)

    current_index = (
        projects.index(project)
    )

    next_project = projects[
        (current_index + 1)
        % len(projects)
    ]

    profile = get_profile()

    return render_template(
        "projects_detail.html",
        profile=profile,
        project=project,
        next_project=next_project,
    )