from flask import render_template, Blueprint
from flask_login import current_user

home_bp = Blueprint("home_bp", __name__, template_folder="templates")


@home_bp.route("/")
def index():
    user = current_user if current_user.is_authenticated else None
    return render_template("home/index.html", user=user)
