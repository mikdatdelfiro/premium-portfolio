from flask_wtf import FlaskForm

from wtforms import (
    BooleanField,
    IntegerField,
    StringField,
    SubmitField,
    TextAreaField,
)

from wtforms.validators import (
    DataRequired,
    Length,
    NumberRange,
    Optional,
)


# ==========================================================
# SKILL
# ==========================================================

class SkillForm(FlaskForm):

    name = StringField(
        "Skill Name",
        validators=[
            DataRequired(),
            Length(max=120),
        ],
    )

    category = StringField(
        "Category",
        validators=[
            DataRequired(),
            Length(max=120),
        ],
    )

    level = IntegerField(
        "Skill Level",
        validators=[
            DataRequired(),
            NumberRange(
                min=0,
                max=100,
            ),
        ],
        default=80,
    )

    sort_order = IntegerField(
        "Sort Order",
        validators=[
            Optional(),
        ],
        default=0,
    )

    published = BooleanField(
        "Published",
        default=True,
    )

    submit = SubmitField(
        "Save Skill"
    )


# ==========================================================
# TECHNOLOGY
# ==========================================================

class TechnologyForm(FlaskForm):

    name = StringField(
        "Technology Name",
        validators=[
            DataRequired(),
            Length(max=120),
        ],
    )

    sort_order = IntegerField(
        "Sort Order",
        validators=[
            Optional(),
        ],
        default=0,
    )

    published = BooleanField(
        "Published",
        default=True,
    )

    submit = SubmitField(
        "Save Technology"
    )


# ==========================================================
# EXPERIENCE
# ==========================================================

class ExperienceForm(FlaskForm):

    period = StringField(
        "Period",
        validators=[
            DataRequired(),
            Length(max=120),
        ],
    )

    role = StringField(
        "Role",
        validators=[
            DataRequired(),
            Length(max=180),
        ],
    )

    company = StringField(
        "Company",
        validators=[
            DataRequired(),
            Length(max=180),
        ],
    )

    description = TextAreaField(
        "Description",
        validators=[
            DataRequired(),
        ],
    )

    sort_order = IntegerField(
        "Sort Order",
        validators=[
            Optional(),
        ],
        default=0,
    )

    published = BooleanField(
        "Published",
        default=True,
    )

    submit = SubmitField(
        "Save Experience"
    )


# ==========================================================
# DELETE
# ==========================================================

class ContentDeleteForm(FlaskForm):

    submit = SubmitField(
        "Delete"
    )