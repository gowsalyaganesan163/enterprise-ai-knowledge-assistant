
from flask import Flask, render_template
from config import Config

from routes.upload_routes import upload_bp
from routes.chat_routes import chat_bp
from routes.dashboard_routes import dashboard_bp

from database.db import initialize_database


def create_app():
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Create required directories
    Config.UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
    Config.VECTOR_STORE_FOLDER.mkdir(parents=True, exist_ok=True)

    # Initialize SQLite database and create tables
    initialize_database()

    # Register blueprints
    app.register_blueprint(upload_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(dashboard_bp)

    # Home page
    @app.route("/")
    def home():
        return render_template("index.html")

    # Health check endpoint
    @app.route("/health")
    def health_check():
        return {"status": "healthy"}, 200

    return app


# Create Flask application
app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
