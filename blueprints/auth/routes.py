from flask import render_template, redirect, url_for, request, Blueprint
from blueprints.app import bcrypt, db, login_manager
from blueprints.auth.models import User
from flask_login import login_user, logout_user, login_required

auth_bp = Blueprint("auth_bp", __name__, template_folder="templates")


@login_manager.user_loader
def load_user(uid):
    return User.query.get(int(uid))

@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        email = request.form["email"] or ""
        hashed_password = bcrypt.generate_password_hash(password)
        user = User(username=username, password=hashed_password, email=email)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("auth_bp.login"))
    return render_template("auth/signup.html")

@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for("home_bp.index"))
        return render_template("auth/login.html", error="Invalid username or password")
    return render_template("auth/login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth_bp.login"))
