from pathlib import Path
from uuid import uuid4

import cloudinary
import cloudinary.uploader

from cloudinary.utils import cloudinary_url

from flask import (
    current_app,
    url_for,
)

from PIL import (
    Image,
    UnidentifiedImageError,
)


# ==========================================================
# CONSTANTS
# ==========================================================

ALLOWED_IMAGE_FORMATS = {
    "JPEG": "jpg",
    "PNG": "png",
    "WEBP": "webp",
}


# ==========================================================
# MEDIA CONFIGURATION
# ==========================================================

def configure_media(app):

    backend = (
        app.config.get(
            "MEDIA_BACKEND",
            "local",
        )
        .strip()
        .lower()
    )

    if backend != "cloudinary":
        return

    required_settings = {
        "CLOUDINARY_CLOUD_NAME": (
            app.config.get(
                "CLOUDINARY_CLOUD_NAME"
            )
        ),
        "CLOUDINARY_API_KEY": (
            app.config.get(
                "CLOUDINARY_API_KEY"
            )
        ),
        "CLOUDINARY_API_SECRET": (
            app.config.get(
                "CLOUDINARY_API_SECRET"
            )
        ),
    }

    missing = [
        name
        for name, value
        in required_settings.items()
        if not value
    ]

    if missing:

        raise RuntimeError(
            (
                "Cloudinary configuration "
                "belum lengkap: "
                + ", ".join(missing)
            )
        )

    cloudinary.config(
        cloud_name=required_settings[
            "CLOUDINARY_CLOUD_NAME"
        ],
        api_key=required_settings[
            "CLOUDINARY_API_KEY"
        ],
        api_secret=required_settings[
            "CLOUDINARY_API_SECRET"
        ],
        secure=True,
    )


# ==========================================================
# BACKEND
# ==========================================================

def get_media_backend():

    return (
        current_app.config.get(
            "MEDIA_BACKEND",
            "local",
        )
        .strip()
        .lower()
    )


# ==========================================================
# IMAGE VALIDATION
# ==========================================================

def validate_image(
    file_storage,
):

    if (
        not file_storage
        or not file_storage.filename
    ):

        raise ValueError(
            "File gambar tidak ditemukan."
        )

    stream = (
        file_storage.stream
    )

    try:

        stream.seek(0)

        image = Image.open(
            stream
        )

        image_format = (
            image.format
        )

        image.verify()

    except (
        UnidentifiedImageError,
        OSError,
    ) as error:

        stream.seek(0)

        raise ValueError(
            "File bukan gambar yang valid."
        ) from error

    finally:

        stream.seek(0)

    if (
        image_format
        not in ALLOWED_IMAGE_FORMATS
    ):

        raise ValueError(
            (
                "Format gambar tidak didukung. "
                "Gunakan JPG, PNG, atau WebP."
            )
        )

    return (
        ALLOWED_IMAGE_FORMATS[
            image_format
        ]
    )


# ==========================================================
# SAVE IMAGE
# ==========================================================

def save_image(
    file_storage,
    folder="projects",
):

    extension = validate_image(
        file_storage
    )

    backend = (
        get_media_backend()
    )

    if backend == "cloudinary":

        return _save_cloudinary_image(
            file_storage,
            folder,
        )

    return _save_local_image(
        file_storage,
        folder,
        extension,
    )


# ==========================================================
# LOCAL IMAGE
# ==========================================================

def _save_local_image(
    file_storage,
    folder,
    extension,
):

    filename = (
        f"{uuid4().hex}."
        f"{extension}"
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

    file_storage.stream.seek(0)

    file_storage.save(
        destination
    )

    return (
        f"{folder}/{filename}"
    )


# ==========================================================
# CLOUDINARY IMAGE
# ==========================================================

def _save_cloudinary_image(
    file_storage,
    folder,
):

    public_id = (
        f"portfolio/"
        f"{folder}/"
        f"{uuid4().hex}"
    )

    file_storage.stream.seek(0)

    try:

        result = (
            cloudinary.uploader.upload(
                file_storage.stream,
                resource_type="image",
                public_id=public_id,
                overwrite=False,
            )
        )

    except Exception as error:

        current_app.logger.exception(
                "Cloudinary image upload failed."
            )

        raise ValueError(
                "Upload gambar ke Cloudinary gagal."
        ) from error

    uploaded_public_id = (
        result.get(
            "public_id"
        )
    )

    if not uploaded_public_id:

        raise ValueError(
            "Cloudinary tidak mengembalikan public ID."
        )

    return (
        "cloudinary:image:"
        f"{uploaded_public_id}"
    )


# ==========================================================
# SAVE PDF
# ==========================================================

def save_pdf(
    file_storage,
    folder="documents",
):

    if (
        not file_storage
        or not file_storage.filename
    ):

        raise ValueError(
            "File PDF tidak ditemukan."
        )

    file_storage.stream.seek(0)

    header = (
        file_storage.stream
        .read(5)
    )

    file_storage.stream.seek(0)

    if header != b"%PDF-":

        raise ValueError(
            "File CV bukan PDF yang valid."
        )

    backend = (
        get_media_backend()
    )

    if backend == "cloudinary":

        return _save_cloudinary_pdf(
            file_storage,
            folder,
        )

    return _save_local_pdf(
        file_storage,
        folder,
    )


# ==========================================================
# LOCAL PDF
# ==========================================================

def _save_local_pdf(
    file_storage,
    folder,
):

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

    file_storage.stream.seek(0)

    file_storage.save(
        destination
    )

    return (
        f"{folder}/{filename}"
    )


# ==========================================================
# CLOUDINARY PDF
# ==========================================================

def _save_cloudinary_pdf(
    file_storage,
    folder,
):

    public_id = (
        f"portfolio/"
        f"{folder}/"
        f"{uuid4().hex}.pdf"
    )

    file_storage.stream.seek(0)

    try:

        result = (
            cloudinary.uploader.upload(
                file_storage.stream,
                resource_type="raw",
                public_id=public_id,
                overwrite=False,
            )
        )

    except Exception as error:

        raise ValueError(
            "Upload PDF ke Cloudinary gagal."
        ) from error

    uploaded_public_id = (
        result.get(
            "public_id"
        )
    )

    if not uploaded_public_id:

        raise ValueError(
            "Cloudinary tidak mengembalikan public ID."
        )

    return (
        "cloudinary:raw:"
        f"{uploaded_public_id}"
    )


# ==========================================================
# MEDIA URL
# ==========================================================

def media_url(
    reference,
):

    if not reference:
        return ""

    reference = str(
        reference
    )

    # ======================================================
    # ALREADY ABSOLUTE
    # ======================================================

    if reference.startswith(
        (
            "https://",
            "http://",
        )
    ):

        return reference

    # ======================================================
    # CLOUDINARY
    # ======================================================

    if reference.startswith(
        "cloudinary:"
    ):

        try:

            (
                _,
                resource_type,
                public_id,
            ) = reference.split(
                ":",
                2,
            )

        except ValueError:

            return ""

        url, _ = cloudinary_url(
            public_id,
            resource_type=resource_type,
            secure=True,
        )

        return url

    # ======================================================
    # LEGACY / LOCAL
    # ======================================================

    return url_for(
        "static",
        filename=(
            "uploads/"
            + reference.lstrip("/")
        ),
    )


# ==========================================================
# DELETE MEDIA
# ==========================================================

def delete_image(
    reference,
):

    if not reference:
        return

    reference = str(
        reference
    )

    # ======================================================
    # CLOUDINARY
    # ======================================================

    if reference.startswith(
        "cloudinary:"
    ):

        try:

            (
                _,
                resource_type,
                public_id,
            ) = reference.split(
                ":",
                2,
            )

        except ValueError:

            return

        try:

            cloudinary.uploader.destroy(
                public_id,
                resource_type=resource_type,
                invalidate=True,
            )

        except Exception:

            current_app.logger.exception(
                (
                    "Gagal menghapus media "
                    "Cloudinary: %s"
                ),
                public_id,
            )

        return

    # ======================================================
    # ABSOLUTE EXTERNAL URL
    # ======================================================

    if reference.startswith(
        (
            "https://",
            "http://",
        )
    ):

        return

    # ======================================================
    # LOCAL FILE
    # ======================================================

    upload_root = (
        Path(
            current_app.config[
                "UPLOAD_FOLDER"
            ]
        )
        .resolve()
    )

    file_path = (
        upload_root
        / reference
    ).resolve()

    try:

        file_path.relative_to(
            upload_root
        )

    except ValueError:

        current_app.logger.warning(
            "Unsafe media delete path rejected."
        )

        return

    try:

        if file_path.is_file():

            file_path.unlink()

    except OSError:

        current_app.logger.exception(
            (
                "Gagal menghapus local media: %s"
            ),
            file_path,
        )