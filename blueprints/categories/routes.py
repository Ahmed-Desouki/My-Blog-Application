from flask import request, render_template, redirect, url_for, Blueprint
from flask_login import login_required, current_user
from blueprints.categories.models import Category
from blueprints.articles.models import Article
from blueprints.app import db

categories_bp = Blueprint("categories_bp", __name__, template_folder="templates")


@categories_bp.route("/")
def index():
    categories = Category.query.all()
    return render_template("categories/index.html", categories=categories)

@categories_bp.route('/<int:cid>')
def category_articles(cid):
    category = Category.query.get_or_404(cid)
    articles = Article.query.filter_by(cid_fk=category.cid).all()
    categories = Category.query.all()
    category_names = {item.cid: item.name for item in categories}
    return render_template("articles/index.html", articles=articles, category_names=category_names)
