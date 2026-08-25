from flask_wtf import FlaskForm

from flask_wtf.file import (
    FileField,
    FileAllowed,
)

from wtforms import (
    BooleanField,
    SubmitField,
)


class ProfileImageForm(
    FlaskForm
):

    image = FileField(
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

    remove_image = BooleanField(
        "Remove current image"
    )

    submit = SubmitField(
        "Update Profile Image"
    )