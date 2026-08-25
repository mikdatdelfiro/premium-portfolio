from datetime import datetime

from extensions import db


class Project(db.Model):

    __tablename__ = "projects"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    title = db.Column(
        db.String(150),
        nullable=False,
    )

    slug = db.Column(
        db.String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    display_title = db.Column(
        db.String(150),
        nullable=False,
    )

    category = db.Column(
        db.String(150),
        nullable=False,
    )

    year = db.Column(
        db.String(10),
        nullable=False,
    )

    client = db.Column(
        db.String(150),
        default="Independent",
    )

    role = db.Column(
        db.String(200),
        default="Creative Development",
    )

    duration = db.Column(
        db.String(80),
        default="Selected Project",
    )

    description = db.Column(
        db.Text,
        nullable=False,
    )

    overview = db.Column(
        db.Text,
        nullable=False,
    )

    challenge = db.Column(
        db.Text,
        nullable=False,
    )

    solution = db.Column(
        db.Text,
        nullable=False,
    )

    technologies_text = db.Column(
        db.Text,
        default="",
    )

    theme = db.Column(
        db.String(20),
        default="one",
    )

    # ======================================================
    # MEDIA
    # ======================================================

    cover_image = db.Column(
        db.String(255),
        nullable=True,
    )

    cover_alt = db.Column(
        db.String(255),
        nullable=True,
    )

    # ======================================================
    # SEO
    # ======================================================

    seo_title = db.Column(
        db.String(180),
        nullable=True,
    )

    seo_description = db.Column(
        db.String(320),
        nullable=True,
    )

    seo_keywords = db.Column(
        db.String(500),
        nullable=True,
    )

    # ======================================================

    published = db.Column(
        db.Boolean,
        default=True,
        nullable=False,
    )

    featured = db.Column(
        db.Boolean,
        default=False,
        nullable=False,
    )

    sort_order = db.Column(
        db.Integer,
        default=0,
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

    gallery = db.relationship(
        "ProjectImage",
        back_populates="project",
        cascade="all, delete-orphan",
        order_by="ProjectImage.sort_order",
    )

    @property
    def technologies(self):

        if not self.technologies_text:
            return []

        return [
            item.strip()
            for item
            in self.technologies_text.split(",")
            if item.strip()
        ]