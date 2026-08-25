from datetime import datetime

from extensions import db


class Experience(db.Model):
    __tablename__ = "experiences"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    period = db.Column(
        db.String(120),
        nullable=False,
    )

    role = db.Column(
        db.String(180),
        nullable=False,
    )

    company = db.Column(
        db.String(180),
        nullable=False,
    )

    description = db.Column(
        db.Text,
        nullable=False,
    )

    sort_order = db.Column(
        db.Integer,
        default=0,
        nullable=False,
    )

    published = db.Column(
        db.Boolean,
        default=True,
        nullable=False,
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )