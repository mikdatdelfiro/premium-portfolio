from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    url_for,
)

from flask_login import login_required

from extensions import db

from models.skill import Skill
from models.technology import Technology
from models.experience import Experience

from forms.content import (
    ContentDeleteForm,
    ExperienceForm,
    SkillForm,
    TechnologyForm,
)


# ==========================================================
# BLUEPRINT
# ==========================================================

content_bp = Blueprint(
    "content",
    __name__,
    url_prefix="/admin/content",
)


# ==========================================================
# CONTENT MANAGER
# ==========================================================

@content_bp.route("/")
@login_required
def index():

    skills = (
        Skill.query
        .order_by(
            Skill.sort_order.asc(),
            Skill.id.asc(),
        )
        .all()
    )

    technologies = (
        Technology.query
        .order_by(
            Technology.sort_order.asc(),
            Technology.id.asc(),
        )
        .all()
    )

    experiences = (
        Experience.query
        .order_by(
            Experience.sort_order.asc(),
            Experience.id.asc(),
        )
        .all()
    )

    delete_form = (
        ContentDeleteForm()
    )

    stats = {
        "skills": len(skills),
        "technologies": len(
            technologies
        ),
        "experiences": len(
            experiences
        ),
    }

    return render_template(
        "admin/content/index.html",
        skills=skills,
        technologies=technologies,
        experiences=experiences,
        delete_form=delete_form,
        stats=stats,
    )


# ==========================================================
# CREATE SKILL
# ==========================================================

@content_bp.route(
    "/skill/new",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def create_skill():

    form = SkillForm()

    if form.validate_on_submit():

        skill = Skill(
            name=form.name.data,
            category=form.category.data,
            level=form.level.data,
            sort_order=(
                form.sort_order.data or 0
            ),
            published=form.published.data,
        )

        db.session.add(
            skill
        )

        db.session.commit()

        flash(
            "Skill berhasil dibuat.",
            "success",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    return render_template(
        "admin/content/skill_form.html",
        form=form,
        page_title="New Skill",
    )


# ==========================================================
# EDIT SKILL
# ==========================================================

@content_bp.route(
    "/skill/<int:skill_id>/edit",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def edit_skill(
    skill_id,
):

    skill = db.get_or_404(
        Skill,
        skill_id,
    )

    form = SkillForm(
        obj=skill
    )

    if form.validate_on_submit():

        skill.name = (
            form.name.data
        )

        skill.category = (
            form.category.data
        )

        skill.level = (
            form.level.data
        )

        skill.sort_order = (
            form.sort_order.data or 0
        )

        skill.published = (
            form.published.data
        )

        db.session.commit()

        flash(
            "Skill berhasil diperbarui.",
            "success",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    return render_template(
        "admin/content/skill_form.html",
        form=form,
        page_title="Edit Skill",
        skill=skill,
    )


# ==========================================================
# DELETE SKILL
# ==========================================================

@content_bp.post(
    "/skill/<int:skill_id>/delete"
)
@login_required
def delete_skill(
    skill_id,
):

    form = ContentDeleteForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    skill = db.get_or_404(
        Skill,
        skill_id,
    )

    db.session.delete(
        skill
    )

    db.session.commit()

    flash(
        "Skill berhasil dihapus.",
        "success",
    )

    return redirect(
        url_for(
            "content.index"
        )
    )


# ==========================================================
# CREATE TECHNOLOGY
# ==========================================================

@content_bp.route(
    "/technology/new",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def create_technology():

    form = TechnologyForm()

    if form.validate_on_submit():

        technology = Technology(
            name=form.name.data,
            sort_order=(
                form.sort_order.data or 0
            ),
            published=form.published.data,
        )

        db.session.add(
            technology
        )

        db.session.commit()

        flash(
            "Technology berhasil dibuat.",
            "success",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    return render_template(
        "admin/content/technology_form.html",
        form=form,
        page_title="New Technology",
    )


# ==========================================================
# EDIT TECHNOLOGY
# ==========================================================

@content_bp.route(
    "/technology/<int:technology_id>/edit",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def edit_technology(
    technology_id,
):

    technology = db.get_or_404(
        Technology,
        technology_id,
    )

    form = TechnologyForm(
        obj=technology
    )

    if form.validate_on_submit():

        technology.name = (
            form.name.data
        )

        technology.sort_order = (
            form.sort_order.data or 0
        )

        technology.published = (
            form.published.data
        )

        db.session.commit()

        flash(
            "Technology berhasil diperbarui.",
            "success",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    return render_template(
        "admin/content/technology_form.html",
        form=form,
        page_title="Edit Technology",
        technology=technology,
    )


# ==========================================================
# DELETE TECHNOLOGY
# ==========================================================

@content_bp.post(
    "/technology/<int:technology_id>/delete"
)
@login_required
def delete_technology(
    technology_id,
):

    form = ContentDeleteForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    technology = db.get_or_404(
        Technology,
        technology_id,
    )

    db.session.delete(
        technology
    )

    db.session.commit()

    flash(
        "Technology berhasil dihapus.",
        "success",
    )

    return redirect(
        url_for(
            "content.index"
        )
    )


# ==========================================================
# CREATE EXPERIENCE
# ==========================================================

@content_bp.route(
    "/experience/new",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def create_experience():

    form = ExperienceForm()

    if form.validate_on_submit():

        experience = Experience(
            period=form.period.data,
            role=form.role.data,
            company=form.company.data,
            description=(
                form.description.data
            ),
            sort_order=(
                form.sort_order.data or 0
            ),
            published=form.published.data,
        )

        db.session.add(
            experience
        )

        db.session.commit()

        flash(
            "Experience berhasil dibuat.",
            "success",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    return render_template(
        "admin/content/experience_form.html",
        form=form,
        page_title="New Experience",
    )


# ==========================================================
# EDIT EXPERIENCE
# ==========================================================

@content_bp.route(
    "/experience/<int:experience_id>/edit",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def edit_experience(
    experience_id,
):

    experience = db.get_or_404(
        Experience,
        experience_id,
    )

    form = ExperienceForm(
        obj=experience
    )

    if form.validate_on_submit():

        experience.period = (
            form.period.data
        )

        experience.role = (
            form.role.data
        )

        experience.company = (
            form.company.data
        )

        experience.description = (
            form.description.data
        )

        experience.sort_order = (
            form.sort_order.data or 0
        )

        experience.published = (
            form.published.data
        )

        db.session.commit()

        flash(
            "Experience berhasil diperbarui.",
            "success",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    return render_template(
        "admin/content/experience_form.html",
        form=form,
        page_title="Edit Experience",
        experience=experience,
    )


# ==========================================================
# DELETE EXPERIENCE
# ==========================================================

@content_bp.post(
    "/experience/<int:experience_id>/delete"
)
@login_required
def delete_experience(
    experience_id,
):

    form = ContentDeleteForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "content.index"
            )
        )

    experience = db.get_or_404(
        Experience,
        experience_id,
    )

    db.session.delete(
        experience
    )

    db.session.commit()

    flash(
        "Experience berhasil dihapus.",
        "success",
    )

    return redirect(
        url_for(
            "content.index"
        )
    )