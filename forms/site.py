from flask_wtf import FlaskForm

from flask_wtf.file import (
    FileAllowed,
    FileField,
)

from wtforms import (
    BooleanField,
    StringField,
    SubmitField,
    TextAreaField,
)

from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    Optional,
)


class SiteSettingsForm(FlaskForm):

    # ======================================================
    # IDENTITY
    # ======================================================

    name = StringField(
        "Full Name",
        validators=[
            DataRequired(),
            Length(max=150),
        ],
    )

    first_name = StringField(
        "First Name",
        validators=[
            DataRequired(),
            Length(max=80),
        ],
    )

    last_name = StringField(
        "Last Name",
        validators=[
            DataRequired(),
            Length(max=80),
        ],
    )

    initial = StringField(
        "Initial",
        validators=[
            DataRequired(),
            Length(max=5),
        ],
    )

    role = StringField(
        "Profession / Role",
        validators=[
            DataRequired(),
            Length(max=200),
        ],
    )

    location = StringField(
        "Location",
        validators=[
            Optional(),
            Length(max=150),
        ],
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email(),
            Length(max=150),
        ],
    )

    availability = StringField(
        "Availability",
        validators=[
            Optional(),
            Length(max=200),
        ],
    )

    short_bio = TextAreaField(
        "Short Bio",
        validators=[
            Optional(),
        ],
    )

    bio = TextAreaField(
        "Full Bio",
        validators=[
            Optional(),
        ],
    )

    # ======================================================
    # PROFILE MEDIA
    # ======================================================

    profile_image_upload = FileField(
        "Profile Image",
        validators=[
            FileAllowed(
                [
                    "jpg",
                    "jpeg",
                    "png",
                    "webp",
                ],
                "Gunakan JPG, PNG atau WebP.",
            )
        ],
    )

    remove_profile_image = BooleanField(
        "Remove current profile image"
    )

    # ======================================================
    # CV
    # ======================================================

    cv_upload = FileField(
        "CV / Resume",
        validators=[
            FileAllowed(
                ["pdf"],
                "CV harus berupa file PDF.",
            )
        ],
    )

    remove_cv = BooleanField(
        "Remove current CV"
    )

    # ======================================================
    # SOCIAL MEDIA
    # ======================================================

    instagram_url = StringField(
        "Instagram URL",
        validators=[
            Optional(),
            Length(max=255),
        ],
    )

    linkedin_url = StringField(
        "LinkedIn URL",
        validators=[
            Optional(),
            Length(max=255),
        ],
    )

    github_url = StringField(
        "GitHub URL",
        validators=[
            Optional(),
            Length(max=255),
        ],
    )

    # ======================================================
    # SEO
    # ======================================================

    site_title = StringField(
        "Site Title",
        validators=[
            DataRequired(),
            Length(max=180),
        ],
    )

    meta_description = TextAreaField(
        "Meta Description",
        validators=[
            Optional(),
            Length(max=320),
        ],
    )

    meta_keywords = StringField(
        "Meta Keywords",
        validators=[
            Optional(),
            Length(max=500),
        ],
    )

    submit = SubmitField(
        "Save Settings"
    )