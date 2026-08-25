from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    TextAreaField,
    SubmitField,
)

from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    Optional,
)


class ContactForm(FlaskForm):

    name = StringField(
        "Name",
        validators=[
            DataRequired(),
            Length(
                min=2,
                max=120,
            ),
        ],
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email(),
            Length(max=180),
        ],
    )

    subject = StringField(
        "Subject",
        validators=[
            DataRequired(),
            Length(
                min=3,
                max=180,
            ),
        ],
    )

    message = TextAreaField(
        "Message",
        validators=[
            DataRequired(),
            Length(
                min=10,
                max=3000,
            ),
        ],
    )

    # Honeypot anti-spam.
    # User normal tidak akan melihat field ini.
    website = StringField(
        "Website",
        validators=[
            Optional(),
            Length(max=200),
        ],
    )

    submit = SubmitField(
        "Send Message"
    )


class MessageActionForm(FlaskForm):

    submit = SubmitField(
        "Submit"
    )