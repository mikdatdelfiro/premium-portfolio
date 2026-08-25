import time

from datetime import (
    datetime,
    timedelta,
)

from flask import (
    Blueprint,
    flash,
    redirect,
    session,
    url_for,
)

from extensions import (
    db,
    limiter,
)

from forms.contact import ContactForm
from models.contact_message import ContactMessage


contact_bp = Blueprint(
    "contact",
    __name__,
    url_prefix="/contact",
)


# ==========================================================
# SUBMIT CONTACT FORM
# ==========================================================

@contact_bp.post("/")
@limiter.limit(
    "5 per minute"
)

def submit():

    form = ContactForm()

    home_url = url_for(
        "main.home",
        _anchor="contact",
    )

    # ======================================================
    # FORM VALIDATION
    # ======================================================

    if not form.validate_on_submit():

        errors = []

        for field_errors in form.errors.values():
            errors.extend(field_errors)

        if errors:

            flash(
                errors[0],
                "error",
            )

        else:

            flash(
                "Form tidak valid.",
                "error",
            )

        return redirect(
            home_url
        )

    # ======================================================
    # HONEYPOT
    # ======================================================

    honeypot = (
        form.website.data
        or ""
    ).strip()

    if honeypot:

        # Jangan memberi tahu bot
        # bahwa pesan ditolak.
        flash(
            "Pesan berhasil dikirim.",
            "success",
        )

        return redirect(
            home_url
        )

    # ======================================================
    # SIMPLE SUBMISSION COOLDOWN
    # ======================================================

    now_timestamp = time.time()

    last_submit = session.get(
        "last_contact_submit",
        0,
    )

    if (
        now_timestamp
        - last_submit
        < 20
    ):

        flash(
            "Mohon tunggu sebentar sebelum mengirim pesan lagi.",
            "error",
        )

        return redirect(
            home_url
        )

    # ======================================================
    # NORMALIZE INPUT
    # ======================================================

    name = (
        form.name.data.strip()
    )

    email = (
        form.email.data
        .strip()
        .lower()
    )

    subject = (
        form.subject.data.strip()
    )

    message_text = (
        form.message.data.strip()
    )

    # ======================================================
    # DUPLICATE PROTECTION
    # ======================================================

    duplicate_since = (
        datetime.utcnow()
        - timedelta(minutes=3)
    )

    duplicate = (
        ContactMessage.query
        .filter(
            ContactMessage.email
            == email,

            ContactMessage.message
            == message_text,

            ContactMessage.created_at
            >= duplicate_since,
        )
        .first()
    )

    if duplicate:

        session[
            "last_contact_submit"
        ] = now_timestamp

        flash(
            "Pesan berhasil dikirim.",
            "success",
        )

        return redirect(
            home_url
        )

    # ======================================================
    # SAVE MESSAGE
    # ======================================================

    contact_message = ContactMessage(
        name=name,
        email=email,
        subject=subject,
        message=message_text,
    )

    try:

        db.session.add(
            contact_message
        )

        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    session[
        "last_contact_submit"
    ] = now_timestamp

    flash(
        "Pesan berhasil dikirim. Terima kasih.",
        "success",
    )

    return redirect(
        home_url
    )