from pathlib import Path

from flask import Flask, send_from_directory

from backend.database.db import init_db

from backend.routes.birthday_routes import birthday_bp

from backend.routes.calendar_routes import calendar_bp


BASE_DIR = Path(__file__).resolve().parent

FRONTEND_DIR = BASE_DIR / "frontend"

UPLOAD_DIR = BASE_DIR / "uploads" / "photos"


def create_app():

    app = Flask(
        __name__,
        static_folder=str(FRONTEND_DIR),
        static_url_path=""
    )

    app.config["UPLOAD_FOLDER"] = str(UPLOAD_DIR)

    app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    init_db()

    app.register_blueprint(
        birthday_bp,
        url_prefix="/api/birthdays"
    )

    app.register_blueprint(
        calendar_bp,
        url_prefix="/api/calendar"
    )

    @app.get("/")
    def home():

        return send_from_directory(
            FRONTEND_DIR,
            "index.html"
        )

    @app.errorhandler(413)
    def file_too_large(error):

        return {
            "error": "The uploaded file is too large. Maximum size is 5 MB."
        }, 413

    return app


app = create_app()


if __name__ == "__main__":

    app.run(debug=True)