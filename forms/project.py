from flask_wtf import FlaskForm

from flask_wtf.file import (
    FileField,
    FileAllowed,
    MultipleFileField,
)

from wtforms import (
    StringField,
    TextAreaField,
    BooleanField,
    IntegerField,
    SelectField,
    SubmitField,
)

from wtforms.validators import (
    DataRequired,
    Optional,
    Length,
)


class ProjectForm(FlaskForm):
    title = StringField(
        "Project Title",
        validators=[
            DataRequired(),
            Length(max=150),
        ],
    )

    seo_title = StringField(
        "SEO Title",
        validators=[
            Optional(),
            Length(max=180),
        ],
    )

    seo_description = TextAreaField(
        "SEO Description",
        validators=[
            Optional(),
            Length(max=320),
        ],
    )

    seo_keywords = StringField(
        "SEO Keywords",
        validators=[
            Optional(),
            Length(max=500),
        ],
    )

    slug = StringField(
        "Slug",
        validators=[
            DataRequired(),
            Length(max=150),
        ],
    )

    display_title = StringField(
        "Display Title",
        validators=[
            DataRequired(),
            Length(max=150),
        ],
    )

    category = StringField(
        "Category",
        validators=[
            DataRequired(),
        ],
    )

    year = StringField(
        "Year",
        validators=[
            DataRequired(),
        ],
    )

    client = StringField(
        "Client",
        validators=[
            Optional(),
        ],
    )

    role = StringField(
        "Role",
        validators=[
            Optional(),
        ],
    )

    duration = StringField(
        "Duration",
        validators=[
            Optional(),
        ],
    )

    description = TextAreaField(
        "Short Description",
        validators=[
            DataRequired(),
        ],
    )

    overview = TextAreaField(
        "Overview",
        validators=[
            DataRequired(),
        ],
    )

    challenge = TextAreaField(
        "Challenge",
        validators=[
            DataRequired(),
        ],
    )

    solution = TextAreaField(
        "Solution",
        validators=[
            DataRequired(),
        ],
    )

    technologies = StringField(
        "Technologies",
        validators=[
            Optional(),
        ],
    )

    theme = SelectField(
        "Visual Theme",
        choices=[
            ("one", "Ice Orb"),
            ("two", "Nord Lines"),
            ("three", "Lumen Sphere"),
        ],
    )

    sort_order = IntegerField(
        "Sort Order",
        default=0,
    )

    featured = BooleanField(
        "Featured"
    )

    published = BooleanField(
        "Published",
        default=True,
    )

    submit = SubmitField(
        "Save Project"
    )

    cover_image = FileField(
        "Cover Image",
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

    cover_alt = StringField(
        "Cover Alt Text",
        validators=[
            Optional(),
            Length(max=255),
        ],
    )

    remove_cover = BooleanField(
        "Remove Current Cover"
    )

    gallery_images = MultipleFileField(
        "Gallery Images"
    )

    submit = SubmitField(
        "Save Project"
    )

class EmptyForm(FlaskForm):
    submit = SubmitField(
        "Submit"
    )