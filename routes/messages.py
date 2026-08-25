from datetime import datetime

from urllib.parse import quote

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from flask_login import (
    login_required,
)

from sqlalchemy import or_

from extensions import db

from forms.contact import (
    MessageActionForm,
)

from models.contact_message import (
    ContactMessage,
)


messages_bp = Blueprint(
    "messages",
    __name__,
    url_prefix="/admin/messages",
)


# ==========================================================
# INBOX
# ==========================================================

@messages_bp.route("/")
@login_required
def index():

    selected_filter = (
        request.args.get(
            "filter",
            "all",
        )
    )

    search_query = (
        request.args.get(
            "q",
            "",
        )
        .strip()
    )

    query = (
        ContactMessage.query
    )

    # ======================================================
    # FILTER
    # ======================================================

    if selected_filter == "unread":

        query = query.filter_by(
            is_read=False,
            is_archived=False,
        )

    elif selected_filter == "read":

        query = query.filter_by(
            is_read=True,
            is_archived=False,
        )

    elif selected_filter == "archived":

        query = query.filter_by(
            is_archived=True,
        )

    else:

        query = query.filter_by(
            is_archived=False,
        )

    # ======================================================
    # SEARCH
    # ======================================================

    if search_query:

        like_query = (
            f"%{search_query}%"
        )

        query = query.filter(
            or_(
                ContactMessage.name.ilike(
                    like_query
                ),
                ContactMessage.email.ilike(
                    like_query
                ),
                ContactMessage.subject.ilike(
                    like_query
                ),
                ContactMessage.message.ilike(
                    like_query
                ),
            )
        )

    messages = (
        query
        .order_by(
            ContactMessage.created_at.desc()
        )
        .all()
    )

    counts = {
        "all": (
            ContactMessage.query
            .filter_by(
                is_archived=False
            )
            .count()
        ),

        "unread": (
            ContactMessage.query
            .filter_by(
                is_read=False,
                is_archived=False,
            )
            .count()
        ),

        "read": (
            ContactMessage.query
            .filter_by(
                is_read=True,
                is_archived=False,
            )
            .count()
        ),

        "archived": (
            ContactMessage.query
            .filter_by(
                is_archived=True
            )
            .count()
        ),
    }

    action_form = (
        MessageActionForm()
    )

    return render_template(
        "admin/messages/index.html",
        messages=messages,
        counts=counts,
        selected_filter=selected_filter,
        search_query=search_query,
        action_form=action_form,
    )


# ==========================================================
# MESSAGE DETAIL
# ==========================================================

@messages_bp.route(
    "/<int:message_id>"
)
@login_required
def detail(
    message_id,
):

    message = db.get_or_404(
        ContactMessage,
        message_id,
    )

    if not message.is_read:

        message.is_read = True

        message.read_at = (
            datetime.utcnow()
        )

        db.session.commit()

    reply_subject = quote(
        f"Re: {message.subject}"
    )

    reply_url = (
        f"mailto:{message.email}"
        f"?subject={reply_subject}"
    )

    action_form = (
        MessageActionForm()
    )

    return render_template(
        "admin/messages/detail.html",
        message=message,
        reply_url=reply_url,
        action_form=action_form,
    )


# ==========================================================
# MARK UNREAD
# ==========================================================

@messages_bp.post(
    "/<int:message_id>/unread"
)
@login_required
def mark_unread(
    message_id,
):

    form = MessageActionForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "messages.index"
            )
        )

    message = db.get_or_404(
        ContactMessage,
        message_id,
    )

    message.is_read = False
    message.read_at = None

    db.session.commit()

    flash(
        "Pesan ditandai belum dibaca.",
        "success",
    )

    return redirect(
        url_for(
            "messages.index"
        )
    )


# ==========================================================
# ARCHIVE
# ==========================================================

@messages_bp.post(
    "/<int:message_id>/archive"
)
@login_required
def archive(
    message_id,
):

    form = MessageActionForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "messages.index"
            )
        )

    message = db.get_or_404(
        ContactMessage,
        message_id,
    )

    message.is_archived = True

    db.session.commit()

    flash(
        "Pesan dipindahkan ke archive.",
        "success",
    )

    return redirect(
        url_for(
            "messages.index"
        )
    )


# ==========================================================
# RESTORE
# ==========================================================

@messages_bp.post(
    "/<int:message_id>/restore"
)
@login_required
def restore(
    message_id,
):

    form = MessageActionForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "messages.index",
                filter="archived",
            )
        )

    message = db.get_or_404(
        ContactMessage,
        message_id,
    )

    message.is_archived = False

    db.session.commit()

    flash(
        "Pesan berhasil dikembalikan.",
        "success",
    )

    return redirect(
        url_for(
            "messages.index",
            filter="archived",
        )
    )


# ==========================================================
# DELETE
# ==========================================================

@messages_bp.post(
    "/<int:message_id>/delete"
)
@login_required
def delete(
    message_id,
):

    form = MessageActionForm()

    if not form.validate_on_submit():

        flash(
            "Permintaan tidak valid.",
            "error",
        )

        return redirect(
            url_for(
                "messages.index"
            )
        )

    message = db.get_or_404(
        ContactMessage,
        message_id,
    )

    db.session.delete(
        message
    )

    db.session.commit()

    flash(
        "Pesan berhasil dihapus.",
        "success",
    )

    return redirect(
        url_for(
            "messages.index"
        )
    )