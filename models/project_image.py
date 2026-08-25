from datetime import datetime

from extensions import db


class ProjectImage(db.Model):

    __tablename__ = "project_images"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    project_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "projects.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    filename = db.Column(
        db.String(255),
        nullable=False,
    )

    alt_text = db.Column(
        db.String(255),
        nullable=True,
    )

    sort_order = db.Column(
        db.Integer,
        default=0,
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
    )

    project = db.relationship(
        "Project",
        back_populates="gallery",
    )