from models.site_settings import SiteSettings


DEFAULT_PROFILE = {
    "name": "YOUR NAME",
    "first_name": "YOUR",
    "last_name": "NAME",
    "initial": "Y",
    "role": "Creative Developer & Digital Designer",
    "location": "Indonesia",
    "email": "hello@example.com",
    "availability": "Available for selected projects",
    "short_bio": (
        "I design and build premium digital experiences "
        "where technology, aesthetics and interaction meet."
    ),
    "bio": (
        "I am a multidisciplinary creative developer focused "
        "on crafting refined digital experiences."
    ),
    "image": None,
    "cv_file": None,
    "site_title": "Premium Creative Portfolio",
    "meta_description": (
        "Creative developer portfolio featuring premium "
        "digital experiences, development and design."
    ),
    "meta_keywords": (
        "portfolio, creative developer, flask, "
        "web development, digital design"
    ),
    "socials": {
        "instagram": "",
        "linkedin": "",
        "github": "",
    },
}


def get_profile():

    settings = SiteSettings.query.first()

    if settings is None:
        return DEFAULT_PROFILE.copy()

    return {
        "name": (
            settings.name
            or DEFAULT_PROFILE["name"]
        ),

        "first_name": (
            settings.first_name
            or DEFAULT_PROFILE["first_name"]
        ),

        "last_name": (
            settings.last_name
            or DEFAULT_PROFILE["last_name"]
        ),

        "initial": (
            settings.initial
            or DEFAULT_PROFILE["initial"]
        ),

        "role": (
            settings.role
            or DEFAULT_PROFILE["role"]
        ),

        "location": (
            settings.location
            or DEFAULT_PROFILE["location"]
        ),

        "email": (
            settings.email
            or DEFAULT_PROFILE["email"]
        ),

        "availability": (
            settings.availability
            or DEFAULT_PROFILE["availability"]
        ),

        "short_bio": (
            settings.short_bio
            or DEFAULT_PROFILE["short_bio"]
        ),

        "bio": (
            settings.bio
            or DEFAULT_PROFILE["bio"]
        ),

        "image": settings.profile_image,

        "cv_file": settings.cv_file,

        "site_title": (
            settings.site_title
            or DEFAULT_PROFILE["site_title"]
        ),

        "meta_description": (
            settings.meta_description
            or DEFAULT_PROFILE["meta_description"]
        ),

        "meta_keywords": (
            settings.meta_keywords
            or DEFAULT_PROFILE["meta_keywords"]
        ),

        "socials": {
            "instagram": (
                settings.instagram_url
                or ""
            ),

            "linkedin": (
                settings.linkedin_url
                or ""
            ),

            "github": (
                settings.github_url
                or ""
            ),
        },
    }