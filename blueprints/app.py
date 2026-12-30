from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

db= SQLAlchemy()
login_manager= LoginManager()
bcrypt= Bcrypt()


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    from blueprints.auth.routes import auth_bp
    from blueprints.home.routes import home_bp
    from blueprints.articles.routes import articles_bp
    from blueprints.categories.routes import categories_bp
    from blueprints.comments.routes import comments_bp

    app.register_blueprint(auth_bp, url_prefix="/")
    app.register_blueprint(home_bp, url_prefix="/home")
    app.register_blueprint(categories_bp, url_prefix="/categories")
    app.register_blueprint(articles_bp, url_prefix="/articles")
    app.register_blueprint(comments_bp, url_prefix="/comments")

    login_manager.login_view = "auth_bp.signup"
    Migrate(app, db)
    return app
