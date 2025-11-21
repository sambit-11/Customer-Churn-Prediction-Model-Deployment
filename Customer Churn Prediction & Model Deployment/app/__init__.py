from flask import Flask, render_template
from app.api import api_bp   # FIXED: correct import path

def create_app():
    app = Flask(
        __name__,
        template_folder="templates",      # ensures templates load
        static_folder="static"            # ensures CSS/JS load
    )

    # Home route for frontend dashboard
    @app.route("/")
    def home():
        return render_template("index.html")

    # Register API blueprint
    app.register_blueprint(api_bp, url_prefix="/api")

    return app
