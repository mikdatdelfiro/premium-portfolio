from flask import (
    Blueprint,
    render_template,
)

from models.project import Project
from services.site import get_profile
from models.skill import Skill
from models.technology import Technology
from models.experience import Experience
from forms.contact import ContactForm

main_bp = Blueprint(
    "main",
    __name__,
)


@main_bp.route("/")
def home():

    profile = get_profile()
 
    contact_form = ContactForm()
 
    skills = (
    Skill.query
    .filter_by(
        published=True
    )
    .order_by(
        Skill.sort_order.asc(),
        Skill.id.asc(),
    )
    .all()
)


    technologies = (
        Technology.query
        .filter_by(
            published=True
        )
        .order_by(
            Technology.sort_order.asc(),
            Technology.id.asc(),
        )
        .all()
)


    experiences = (
        Experience.query
        .filter_by(
            published=True
        )
        .order_by(
            Experience.sort_order.asc(),
            Experience.id.asc(),
        )
        .all()
    )

    projects = (
        Project.query
        .filter_by(
            published=True
        )
        .order_by(
            Project.sort_order.asc(),
            Project.id.asc(),
            Project.created_at.desc(),
        )
        .all()
    )

    return render_template(
        "index.html",
        profile=profile,
        skills=skills,
        technologies=technologies,
        experiences=experiences,
        projects=projects,
        contact_form=contact_form,
    )