from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    url_for,
)

from flask_login import (
    login_required,
    login_user,
    logout_user,
)

from forms.site import SiteSettingsForm

from utils.uploads import (
    delete_image,
    save_image,
    save_pdf,
)

from werkzeug.datastructures import FileStorage

from extensions import (
    db,
    limiter,
)

from models.project import Project
from models.project_image import ProjectImage
from models.site_settings import SiteSettings
from models.user import User
from models.contact_message import ContactMessage

from forms.auth import LoginForm

from forms.project import (
    EmptyForm,
    ProjectForm,
)

from forms.profile import ProfileImageForm

from utils.uploads import (
    delete_image,
    save_image,
)


# ==========================================================
# BLUEPRINT
# ==========================================================

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin",
)


# ==========================================================
# HELPERS
# ==========================================================

def has_uploaded_file(value):
    """
    Memastikan value benar-benar merupakan file upload baru.

    Penting untuk FileField pada halaman Edit Project,
    karena form.cover_image.data dapat berisi string
    dari database, bukan FileStorage.
    """

    return (
        isinstance(value, FileStorage)
        and bool(value.filename)
    )


def get_uploaded_gallery_files(form):
    """
    Mengambil hanya file gallery yang valid
    dari MultipleFileField.
    """

    return [
        image
        for image in (
            form.gallery_images.data
            or []
        )
        if has_uploaded_file(image)
    ]


def cleanup_files(file_paths):
    """
    Menghapus file fisik yang sempat tersimpan
    jika transaksi database gagal.
    """

    for file_path in file_paths:
        delete_image(file_path)


def get_max_gallery_images():
    """
    Mengambil batas maksimal gallery
    dari konfigurasi Flask.
    """

    return current_app.config.get(
        "MAX_GALLERY_IMAGES",
        12,
    )


# ==========================================================
# LOGIN
# ==========================================================

@admin_bp.route(
    "/login",
    methods=[
        "GET",
        "POST",
    ],
)

@limiter.limit(
    "10 per minute"
)

def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = (
            User.query
            .filter_by(
                username=form.username.data
            )
            .first()
        )

        if (
            user
            and user.check_password(
                form.password.data
            )
        ):

            login_user(user)

            flash(
                "Login berhasil.",
                "success",
            )

            return redirect(
                url_for(
                    "admin.dashboard"
                )
            )

        flash(
            "Username atau password salah.",
            "error",
        )

    return render_template(
        "admin/login.html",
        form=form,
    )


# ==========================================================
# LOGOUT
# ==========================================================

@admin_bp.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Anda telah logout.",
        "success",
    )

    return redirect(
        url_for(
            "admin.login"
        )
    )


# ==========================================================
# DASHBOARD
# ==========================================================

@admin_bp.route("/")
@login_required
def dashboard():

    projects = (
        Project.query
        .order_by(
            Project.created_at.desc()
        )
        .all()
    )

    settings = (
        SiteSettings.query.first()
    )

    stats = {
        "projects": (
            Project.query.count()
        ),
        "published": (
            Project.query
            .filter_by(
                published=True
            )
            .count()
        ),
        "drafts": (
            Project.query
            .filter_by(
                published=False
            )
            .count()
        ),
        "featured": (
            Project.query
            .filter_by(
                featured=True
            )
            .count()
        ),
        "images": (
            ProjectImage.query.count()
        ),

        "messages": (
            ContactMessage.query
            .filter_by(
                is_archived=False
            )
            .count()
        ),

        "unread_messages": (
            ContactMessage.query
            .filter_by(
                is_read=False,
                is_archived=False,
            )
            .count()
            ),
    }

    delete_form = EmptyForm()

    return render_template(
        "admin/dashboard.html",
        projects=projects,
        settings=settings,
        stats=stats,
        delete_form=delete_form,
    )
# ==========================================================
# SITE SETTINGS
# ==========================================================

@admin_bp.route(
    "/settings",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def site_settings():

    settings = (
        SiteSettings.query.first()
    )

    if settings is None:

        settings = SiteSettings()

        db.session.add(
            settings
        )

        db.session.commit()

    form = SiteSettingsForm()

    # ======================================================
    # INITIAL VALUES
    # ======================================================

    if not form.is_submitted():

        form.name.data = settings.name
        form.first_name.data = settings.first_name
        form.last_name.data = settings.last_name
        form.initial.data = settings.initial
        form.role.data = settings.role
        form.location.data = settings.location
        form.email.data = settings.email

        form.availability.data = (
            settings.availability
        )

        form.short_bio.data = (
            settings.short_bio
        )

        form.bio.data = (
            settings.bio
        )

        form.instagram_url.data = (
            settings.instagram_url
        )

        form.linkedin_url.data = (
            settings.linkedin_url
        )

        form.github_url.data = (
            settings.github_url
        )

        form.site_title.data = (
            settings.site_title
        )

        form.meta_description.data = (
            settings.meta_description
        )

        form.meta_keywords.data = (
            settings.meta_keywords
        )

    if form.validate_on_submit():

        settings.name = form.name.data

        settings.first_name = (
            form.first_name.data
        )

        settings.last_name = (
            form.last_name.data
        )

        settings.initial = (
            form.initial.data
        )

        settings.role = (
            form.role.data
        )

        settings.location = (
            form.location.data
        )

        settings.email = (
            form.email.data
        )

        settings.availability = (
            form.availability.data
        )

        settings.short_bio = (
            form.short_bio.data
        )

        settings.bio = (
            form.bio.data
        )

        settings.instagram_url = (
            form.instagram_url.data
        )

        settings.linkedin_url = (
            form.linkedin_url.data
        )

        settings.github_url = (
            form.github_url.data
        )

        settings.site_title = (
            form.site_title.data
        )

        settings.meta_description = (
            form.meta_description.data
        )

        settings.meta_keywords = (
            form.meta_keywords.data
        )

        old_profile = (
            settings.profile_image
        )

        old_cv = (
            settings.cv_file
        )

        newly_saved_files = []

        try:

            # ==============================================
            # PROFILE IMAGE
            # ==============================================

            if has_uploaded_file(
                form.profile_image_upload.data
            ):

                new_profile = save_image(
                    form.profile_image_upload.data,
                    "profile",
                )

                newly_saved_files.append(
                    new_profile
                )

                settings.profile_image = (
                    new_profile
                )

            elif (
                form.remove_profile_image.data
            ):

                settings.profile_image = None

            # ==============================================
            # CV
            # ==============================================

            if has_uploaded_file(
                form.cv_upload.data
            ):

                new_cv = save_pdf(
                    form.cv_upload.data,
                    "documents",
                )

                newly_saved_files.append(
                    new_cv
                )

                settings.cv_file = (
                    new_cv
                )

            elif form.remove_cv.data:

                settings.cv_file = None

            db.session.commit()

        except ValueError as error:

            db.session.rollback()

            cleanup_files(
                newly_saved_files
            )

            flash(
                str(error),
                "error",
            )

            return render_template(
                "admin/settings.html",
                form=form,
                settings=settings,
            )

        except Exception:

            db.session.rollback()

            cleanup_files(
                newly_saved_files
            )

            raise

        if (
            old_profile
            and old_profile
            != settings.profile_image
        ):

            delete_image(
                old_profile
            )

        if (
            old_cv
            and old_cv
            != settings.cv_file
        ):

            delete_image(
                old_cv
            )

        flash(
            "Site settings berhasil diperbarui.",
            "success",
        )

        return redirect(
            url_for(
                "admin.site_settings"
            )
        )

    return render_template(
        "admin/settings.html",
        form=form,
        settings=settings,
    )


# ==========================================================
# PROFILE IMAGE
# ==========================================================

@admin_bp.post(
    "/profile/image"
)
@login_required
def update_profile_image():

    form = ProfileImageForm()

    if not form.validate_on_submit():

        flash(
            "Profile image tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "admin.dashboard"
            )
        )

    settings = (
        SiteSettings.query.first()
    )

    if settings is None:

        settings = SiteSettings()

        db.session.add(
            settings
        )

    old_image = (
        settings.profile_image
    )

    new_image = None

    try:

        # ==================================================
        # UPLOAD NEW IMAGE
        # ==================================================

        if has_uploaded_file(
            form.image.data
        ):

            new_image = save_image(
                form.image.data,
                "profile",
            )

            settings.profile_image = (
                new_image
            )

        # ==================================================
        # REMOVE CURRENT IMAGE
        # ==================================================

        elif form.remove_image.data:

            settings.profile_image = None

        db.session.commit()

    except ValueError as error:

        db.session.rollback()

        if new_image:
            delete_image(
                new_image
            )

        flash(
            str(error),
            "error",
        )

        return redirect(
            url_for(
                "admin.dashboard"
            )
        )

    except Exception:

        db.session.rollback()

        if new_image:
            delete_image(
                new_image
            )

        raise

    # ======================================================
    # DELETE PREVIOUS PHYSICAL FILE
    # ======================================================

    if (
        old_image
        and old_image
        != settings.profile_image
    ):

        delete_image(
            old_image
        )

    flash(
        "Profile image berhasil diperbarui.",
        "success",
    )

    return redirect(
        url_for(
            "admin.dashboard"
        )
    )


# ==========================================================
# CREATE PROJECT
# ==========================================================

@admin_bp.route(
    "/project/new",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def create_project():

    form = ProjectForm()

    if form.validate_on_submit():

        # ==================================================
        # CHECK DUPLICATE SLUG
        # ==================================================

        existing_project = (
            Project.query
            .filter_by(
                slug=form.slug.data
            )
            .first()
        )

        if existing_project:

            flash(
                "Slug sudah digunakan.",
                "error",
            )

            return render_template(
                "admin/project_form.html",
                form=form,
                page_title="New Project",
            )

        # ==================================================
        # PREPARE PROJECT
        # ==================================================

        project = Project(
            seo_title=form.seo_title.data,
            seo_description=form.seo_description.data,
            seo_keywords=form.seo_keywords.data,
            
            title=form.title.data,
            slug=form.slug.data,
            display_title=(
                form.display_title.data
            ),
            category=form.category.data,
            year=form.year.data,
            client=form.client.data,
            role=form.role.data,
            duration=form.duration.data,
            description=(
                form.description.data
            ),
            overview=form.overview.data,
            challenge=form.challenge.data,
            solution=form.solution.data,
            technologies_text=(
                form.technologies.data
            ),
            theme=form.theme.data,
            sort_order=(
                form.sort_order.data
                or 0
            ),
            featured=form.featured.data,
            published=form.published.data,
            cover_alt=(
                form.cover_alt.data
                or form.title.data
            ),
        )

        saved_files = []

        try:

            # ==================================================
            # ADD PROJECT
            # ==================================================

            db.session.add(
                project
            )

            # Membuat ID project tanpa commit.
            db.session.flush()

            # ==================================================
            # COVER IMAGE
            # ==================================================

            if has_uploaded_file(
                form.cover_image.data
            ):

                cover_image = save_image(
                    form.cover_image.data,
                    "projects",
                )

                saved_files.append(
                    cover_image
                )

                project.cover_image = (
                    cover_image
                )

            # ==================================================
            # GALLERY
            # ==================================================

            gallery_files = (
                get_uploaded_gallery_files(
                    form
                )
            )

            max_gallery_images = (
                get_max_gallery_images()
            )

            if (
                len(gallery_files)
                > max_gallery_images
            ):

                raise ValueError(
                    (
                        "Maksimal "
                        f"{max_gallery_images} "
                        "gambar gallery."
                    )
                )

            for (
                index,
                image,
            ) in enumerate(
                gallery_files
            ):

                filename = save_image(
                    image,
                    "projects",
                )

                saved_files.append(
                    filename
                )

                gallery_image = (
                    ProjectImage(
                        project=project,
                        filename=filename,
                        alt_text=(
                            f"{project.title} "
                            f"gallery "
                            f"{index + 1}"
                        ),
                        sort_order=index,
                    )
                )

                db.session.add(
                    gallery_image
                )

            # ==================================================
            # COMMIT
            # ==================================================

            db.session.commit()

        except ValueError as error:

            db.session.rollback()

            cleanup_files(
                saved_files
            )

            flash(
                str(error),
                "error",
            )

            return render_template(
                "admin/project_form.html",
                form=form,
                page_title="New Project",
            )

        except Exception:

            db.session.rollback()

            cleanup_files(
                saved_files
            )

            raise

        flash(
            "Project berhasil dibuat.",
            "success",
        )

        return redirect(
            url_for(
                "admin.dashboard"
            )
        )

    return render_template(
        "admin/project_form.html",
        form=form,
        page_title="New Project",
    )


# ==========================================================
# EDIT PROJECT
# ==========================================================

@admin_bp.route(
    "/project/<int:project_id>/edit",
    methods=[
        "GET",
        "POST",
    ],
)
@login_required
def edit_project(
    project_id,
):

    project = db.get_or_404(
        Project,
        project_id,
    )

    form = ProjectForm(
        obj=project
    )
    
    # ======================================================
    # INITIAL FORM DATA
    # ======================================================

    if not form.is_submitted():

        form.technologies.data = (
            project.technologies_text
        )

        # FileField tidak boleh diisi dari string database.
        form.cover_image.data = None

    if form.validate_on_submit():

        # ==================================================
        # CHECK DUPLICATE SLUG
        # ==================================================

        duplicate_project = (
            Project.query
            .filter(
                Project.slug
                == form.slug.data,
                Project.id
                != project.id,
            )
            .first()
        )

        if duplicate_project:

            flash(
                "Slug sudah digunakan.",
                "error",
            )

            return render_template(
                "admin/project_form.html",
                form=form,
                project=project,
                page_title="Edit Project",
            )

        # ==================================================
        # UPDATE TEXT DATA
        # ==================================================

        project.title = (
            form.title.data
        )

        project.slug = (
            form.slug.data
        )

        project.display_title = (
            form.display_title.data
        )

        project.category = (
            form.category.data
        )

        project.year = (
            form.year.data
        )

        project.client = (
            form.client.data
        )

        project.role = (
            form.role.data
        )

        project.duration = (
            form.duration.data
        )

        project.description = (
            form.description.data
        )

        project.overview = (
            form.overview.data
        )

        project.challenge = (
            form.challenge.data
        )

        project.solution = (
            form.solution.data
        )

        project.technologies_text = (
            form.technologies.data
        )

        project.theme = (
            form.theme.data
        )

        project.sort_order = (
            form.sort_order.data
            or 0
        )

        project.featured = (
            form.featured.data
        )

        project.published = (
            form.published.data
        )

        project.cover_alt = (
            form.cover_alt.data
            or project.title
        )

        # ==================================================
        # MEDIA STATE
        # ==================================================

        old_cover = (
            project.cover_image
        )

        newly_saved_files = []

        try:

            # ==================================================
            # NEW COVER
            # ==================================================

            if has_uploaded_file(
                form.cover_image.data
            ):

                new_cover = save_image(
                    form.cover_image.data,
                    "projects",
                )

                newly_saved_files.append(
                    new_cover
                )

                project.cover_image = (
                    new_cover
                )

            # ==================================================
            # REMOVE COVER
            # ==================================================

            elif form.remove_cover.data:

                project.cover_image = None

            # ==================================================
            # ADD GALLERY
            # ==================================================

            gallery_files = (
                get_uploaded_gallery_files(
                    form
                )
            )

            max_gallery_images = (
                get_max_gallery_images()
            )

            current_gallery_count = (
                len(project.gallery)
            )

            total_gallery_count = (
                current_gallery_count
                + len(gallery_files)
            )

            if (
                total_gallery_count
                > max_gallery_images
            ):

                raise ValueError(
                    (
                        "Maksimal "
                        f"{max_gallery_images} "
                        "gambar gallery."
                    )
                )

            start_order = (
                current_gallery_count
            )

            for (
                index,
                image,
            ) in enumerate(
                gallery_files
            ):

                filename = save_image(
                    image,
                    "projects",
                )

                newly_saved_files.append(
                    filename
                )

                gallery_image = (
                    ProjectImage(
                        project=project,
                        filename=filename,
                        alt_text=(
                            f"{project.title} "
                            f"gallery "
                            f"{start_order + index + 1}"
                        ),
                        sort_order=(
                            start_order
                            + index
                        ),
                    )
                )

                db.session.add(
                    gallery_image
                )

            # ==================================================
            # COMMIT
            # ==================================================

            db.session.commit()

        except ValueError as error:

            db.session.rollback()

            cleanup_files(
                newly_saved_files
            )

            flash(
                str(error),
                "error",
            )

            project.seo_title = (
                form.seo_title.data
            )

            project.seo_description = (
                form.seo_description.data
            )

            project.seo_keywords = (
                form.seo_keywords.data
            )

            return render_template(
                "admin/project_form.html",
                form=form,
                project=project,
                page_title="Edit Project",
            )

        except Exception:

            db.session.rollback()

            cleanup_files(
                newly_saved_files
            )

            raise

        # ==================================================
        # DELETE PREVIOUS COVER AFTER COMMIT
        # ==================================================

        if (
            old_cover
            and old_cover
            != project.cover_image
        ):

            delete_image(
                old_cover
            )

        flash(
            "Project berhasil diperbarui.",
            "success",
        )

        return redirect(
            url_for(
                "admin.dashboard"
            )
        )

    return render_template(
        "admin/project_form.html",
        form=form,
        project=project,
        page_title="Edit Project",
    )

# ==========================================================
# DELETE PROJECT GALLERY IMAGE
# ==========================================================

@admin_bp.post(
    "/project/image/<int:image_id>/delete"
)
@login_required
def delete_project_image(
    image_id,
):

    form = EmptyForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "admin.dashboard"
            )
        )

    image = db.get_or_404(
        ProjectImage,
        image_id,
    )

    project_id = (
        image.project_id
    )

    filename = (
        image.filename
    )

    try:

        db.session.delete(
            image
        )

        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    # Hapus file hanya setelah database berhasil.
    delete_image(
        filename
    )

    flash(
        "Gallery image berhasil dihapus.",
        "success",
    )

    return redirect(
        url_for(
            "admin.edit_project",
            project_id=project_id,
        )
    )


# ==========================================================
# DELETE PROJECT
# ==========================================================

@admin_bp.post(
    "/project/<int:project_id>/delete"
)
@login_required
def delete_project(
    project_id,
):

    form = EmptyForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "admin.dashboard"
            )
        )

    project = db.get_or_404(
        Project,
        project_id,
    )

    # ======================================================
    # COLLECT FILES
    # ======================================================

    files_to_delete = []

    if project.cover_image:

        files_to_delete.append(
            project.cover_image
        )

    files_to_delete.extend(
        image.filename
        for image in project.gallery
    )

    # ======================================================
    # DELETE DATABASE RECORD
    # ======================================================

    try:

        db.session.delete(
            project
        )

        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    # ======================================================
    # DELETE PHYSICAL FILES
    # ======================================================

    cleanup_files(
        files_to_delete
    )

    flash(
        "Project berhasil dihapus.",
        "success",
    )

    return redirect(
        url_for(
            "admin.dashboard"
        )
    )
    
    # ==========================================================
# MOVE GALLERY IMAGE
# ==========================================================

@admin_bp.post(
    "/project/<int:project_id>/gallery/"
    "<int:image_id>/move/<direction>"
)
@login_required
def move_gallery_image(
    project_id,
    image_id,
    direction,
):

    form = EmptyForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "admin.edit_project",
                project_id=project_id,
            )
        )

    project = db.get_or_404(
        Project,
        project_id,
    )

    images = sorted(
        project.gallery,
        key=lambda item: (
            item.sort_order,
            item.id,
        ),
    )

    for index, image in enumerate(
        images
    ):
        image.sort_order = index

    current_index = next(
        (
            index
            for index, image
            in enumerate(images)
            if image.id == image_id
        ),
        None,
    )

    if current_index is None:

        flash(
            "Gallery image tidak ditemukan.",
            "error",
        )

        return redirect(
            url_for(
                "admin.edit_project",
                project_id=project_id,
            )
        )

    if (
        direction == "up"
        and current_index > 0
    ):

        other_index = (
            current_index - 1
        )

    elif (
        direction == "down"
        and current_index
        < len(images) - 1
    ):

        other_index = (
            current_index + 1
        )

    else:

        return redirect(
            url_for(
                "admin.edit_project",
                project_id=project_id,
            )
        )

    current_image = (
        images[current_index]
    )

    other_image = (
        images[other_index]
    )

    current_image.sort_order, (
        other_image.sort_order
    ) = (
        other_image.sort_order,
        current_image.sort_order,
    )

    db.session.commit()

    return redirect(
        url_for(
            "admin.edit_project",
            project_id=project_id,
        )
    )