import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///motora.db")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", str(BASE_DIR / "instance" / "uploads"))
    STORAGE_BACKEND = os.getenv("STORAGE_BACKEND", "local")
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH", 16 * 1024 * 1024))
    ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
    SITE_TITLE = os.getenv("SITE_TITLE", "Motora Egypt")
    SITE_TAGLINE = os.getenv("SITE_TAGLINE", "عربيتك اللي بتحلم بيها")
    SITE_DESCRIPTION = os.getenv("SITE_DESCRIPTION", "منصة وسيط لشراء وبيع السيارات في مصر")
    OWNER_NAME = os.getenv("OWNER_NAME", "ENG.Amr Ibrahim")
    OWNER_PHONE = os.getenv("OWNER_PHONE", "+2001070687259")
    WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "+2001070687259")
    WEBSITE_URL = os.getenv("WEBSITE_URL", "http://motora.egypt.for.cars")
    APP_ENV = os.getenv("APP_ENV", "development")
    DEFAULT_LOCALE = os.getenv("DEFAULT_LOCALE", "ar")
    ENABLE_ENGLISH = os.getenv("ENABLE_ENGLISH", "false").lower() in {"1", "true", "yes"}
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "change-me-strong-password")


config = Config()
