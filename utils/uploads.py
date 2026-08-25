from pathlib import Path
from uuid import uuid4

from flask import current_app

from PIL import (
    Image,
    UnidentifiedImageError,
)


ALLOWED_FORMATS = {
    "JPEG": "jpg",
    "PNG": "png",
    "WEBP": "webp",
}


def save_image(
    file_storage,
    folder,
):

    if (
        not file_storage
        or not file_storage.filename
    ):
        return None

    file_storage.stream.seek(0)

    try:

        with Image.open(
            file_storage.stream
        ) as image:

            image_format = (
                image.format or ""
            ).upper()

            if (
                image_format
                not in ALLOWED_FORMATS
            ):
                raise ValueError(
                    "Format gambar tidak didukung."
                )

            width, height = image.size

            if (
                width > 12000
                or height > 12000
            ):
                raise ValueError(
                    "Resolusi gambar terlalu besar."
                )

            image.verify()

    except (
        UnidentifiedImageError,
        OSError,
    ) as error:

        raise ValueError(
            "File bukan gambar yang valid."
        ) from error

    file_storage.stream.seek(0)

    extension = (
        ALLOWED_FORMATS[
            image_format
        ]
    )

    filename = (
        f"{uuid4().hex}.{extension}"
    )

    upload_root = Path(
        current_app.config[
            "UPLOAD_FOLDER"
        ]
    )

    destination_folder = (
        upload_root
        / folder
    )

    destination_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    destination = (
        destination_folder
        / filename
    )

    file_storage.save(
        destination
    )

    return (
        f"{folder}/{filename}"
    )

def save_pdf(
    file_storage,
    folder="documents",
):

    if (
        not file_storage
        or not file_storage.filename
    ):
        return None

    file_storage.stream.seek(0)

    header = file_storage.stream.read(5)

    file_storage.stream.seek(0)

    if header != b"%PDF-":
        raise ValueError(
            "File CV bukan PDF yang valid."
        )

    filename = (
        f"{uuid4().hex}.pdf"
    )

    upload_root = Path(
        current_app.config[
            "UPLOAD_FOLDER"
        ]
    )

    destination_folder = (
        upload_root
        / folder
    )

    destination_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    destination = (
        destination_folder
        / filename
    )

    file_storage.save(
        destination
    )

    return (
        f"{folder}/{filename}"
    )

def delete_image(
    relative_path,
):

    if not relative_path:
        return

    upload_root = Path(
        current_app.config[
            "UPLOAD_FOLDER"
        ]
    ).resolve()

    target = (
        upload_root
        / relative_path
    ).resolve()

    # Perlindungan path traversal.
    try:
        target.relative_to(
            upload_root
        )
    except ValueError:
        return

    if (
        target.exists()
        and target.is_file()
    ):
        target.unlink()