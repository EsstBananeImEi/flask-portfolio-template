from flask import Flask
from .extensions import db


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")
    app.config["SQLALCHEMY_DATABASE_URI"] = app.config.get("DATABASE_URI")
    db.init_app(app)

    @app.template_filter("devicon_svg")
    def devicon_svg_filter(icon_class):
        import re
        match = re.search(r"devicon-(\w+)-(\w+)", icon_class)
        if match:
            name, variant = match.groups()
            return f"icons/skills/svg/{name}-{variant}.svg"
        return None

    from app.main.routes import main
    app.register_blueprint(main)

    return app
