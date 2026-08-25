from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from flask_migrate import Migrate
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_compress import Compress


db = SQLAlchemy()

login_manager = LoginManager()

csrf = CSRFProtect()

migrate = Migrate()

compress = Compress()

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[],
)


login_manager.login_view = (
    "admin.login"
)

login_manager.login_message = (
    "Silakan login terlebih dahulu."
)

login_manager.login_message_category = (
    "info"
)