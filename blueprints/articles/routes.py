from flask import request, render_template, redirect, url_for, Blueprint, current_app
from flask_login import login_required, current_user
from blueprints.articles.models import Article
from blueprints.categories.models import Category
from blueprints.app import db
from werkzeug.utils import secure_filename
import os
import uuid

articles_bp = Blueprint("articles_bp", __name__, template_folder="templates")

def article_page_context(articles):
    categories = Category.query.all()
    category_names = {category.cid: category.name for category in categories}
    return {"articles": articles, 
            "category_names": category_names}

@articles_bp.route("/")
def index():
    articles = Article.query.all()
    return render_template("articles/index.html", **article_page_context(articles))

@articles_bp.route("/add_article", methods=["GET", "POST"])
@login_required
def add_article():
    categories = Category.query.all()
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        image = request.files.get("image")
        cid_fk = request.form.get("cid_fk", type=int)
        Category.query.get_or_404(cid_fk)

        image_filename = None

        if image and image.filename:
            filename = secure_filename(image.filename)
            filename = str(uuid.uuid4()) + "_" + filename

            upload_folder = os.path.join(current_app.static_folder, "uploads")
            os.makedirs(upload_folder, exist_ok=True)

            image.save(os.path.join(upload_folder, filename))
            image_filename = filename

        article = Article(title=title, content=content, image=image_filename, uid_fk=current_user.uid, cid_fk=cid_fk)
        db.session.add(article)
        db.session.commit()
        return redirect(url_for("articles_bp.index"))

    return render_template("articles/add_article.html", categories=categories)

@articles_bp.route("/edit_article/<int:aid>", methods=["GET", "POST"])
@login_required
def edit_article(aid):
    article = Article.query.filter_by(aid=aid).first_or_404()
    categories = Category.query.all()
    if request.method == "POST":
        article.title = request.form["title"]
        article.content = request.form["content"]
        image= request.files["image"]

        if image and image.filename:
            filename= secure_filename(image.filename)
            filename= str(uuid.uuid4())+ "_" + filename

            upload_folder = os.path.join(current_app.static_folder, "uploads")
            image.save(os.path.join(upload_folder, filename))
            
            image_filename= filename
            article.image= image_filename
        cid_fk = request.form.get("cid_fk", type=int)
        article.cid_fk = cid_fk
        db.session.commit()
        return redirect(url_for("articles_bp.index"))
    return render_template("articles/edit_article.html", article=article, categories=categories)

@articles_bp.route("/delete_article/<int:aid>", methods=["POST"])
@login_required
def delete_article(aid):
    article = Article.query.filter_by(aid=aid).first_or_404()
    db.session.delete(article)
    db.session.commit()
    return redirect(url_for("articles_bp.index"))
