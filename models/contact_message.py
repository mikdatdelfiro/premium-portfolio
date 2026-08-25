from datetime import datetime

from extensions import db


class ContactMessage(db.Model):
    __tablename__ = "contact_messages"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    name = db.Column(
        db.String(120),
        nullable=False,
    )

    email = db.Column(
        db.String(180),
        nullable=False,
        index=True,
    )

    subject = db.Column(
        db.String(180),
        nullable=False,
    )

    message = db.Column(
        db.Text,
        nullable=False,
    )

    is_read = db.Column(
        db.Boolean,
        default=False,
        nullable=False,
        index=True,
    )

    is_archived = db.Column(
        db.Boolean,
        default=False,
        nullable=False,
        index=True,
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True,
    )

    read_at = db.Column(
        db.DateTime,
        nullable=True,
    )