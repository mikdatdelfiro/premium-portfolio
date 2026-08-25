from datetime import datetime

from extensions import db


class Skill(db.Model):
    __tablename__ = "skills"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    name = db.Column(
        db.String(120),
        nullable=False,
    )

    category = db.Column(
        db.String(120),
        nullable=False,
    )

    level = db.Column(
        db.Integer,
        default=80,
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