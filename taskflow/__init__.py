"""TaskFlow : gestionnaire de tâches collaboratif (projet pédagogique)."""

from flask import Flask

__version__ = "1.0.0"


def create_app(test_config: dict | None = None) -> Flask:
    """Crée et configure l'application Flask."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(DATABASE="taskflow.sqlite3")
    if test_config:
        app.config.update(test_config)

    from . import db, routes

    db.init_app(app)
    app.register_blueprint(routes.bp)
    return app
