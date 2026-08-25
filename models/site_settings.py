from datetime import datetime

from extensions import db


class SiteSettings(db.Model):
    __tablename__ = "site_settings"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    # ======================================================
    # IDENTITY
    # ======================================================

    name = db.Column(
        db.String(150),
        default="YOUR NAME",
    )

    first_name = db.Column(
        db.String(80),
        default="YOUR",
    )

    last_name = db.Column(
        db.String(80),
        default="NAME",
    )

    initial = db.Column(
        db.String(5),
        default="Y",
    )

    role = db.Column(
        db.String(200),
        default="Creative Developer & Digital Designer",
    )

    location = db.Column(
        db.String(150),
        default="Indonesia",
    )

    email = db.Column(
        db.String(150),
        default="hello@example.com",
    )

    availability = db.Column(
        db.String(200),
        default="Available for selected projects",
    )

    short_bio = db.Column(
        db.Text,
        nullable=True,
    )

    bio = db.Column(
        db.Text,
        nullable=True,
    )

    # ======================================================
    # MEDIA
    # ======================================================

    profile_image = db.Column(
        db.String(255),
        nullable=True,
    )

    cv_file = db.Column(
        db.String(255),
        nullable=True,
    )

    # ======================================================
    # SOCIAL
    # ======================================================

    instagram_url = db.Column(
        db.String(255),
        nullable=True,
    )

    linkedin_url = db.Column(
        db.String(255),
        nullable=True,
    )

    github_url = db.Column(
        db.String(255),
        nullable=True,
    )

    # ======================================================
    # SEO
    # ======================================================

    site_title = db.Column(
        db.String(180),
        default="Premium Creative Portfolio",
    )

    meta_description = db.Column(
        db.String(320),
        nullable=True,
    )

    meta_keywords = db.Column(
        db.String(500),
        nullable=True,
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )