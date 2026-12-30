from flask import request, render_template, redirect, url_for, Blueprint
from flask_login import login_required, current_user
from blueprints.comments.models import Comment
from blueprints.auth.models import User
from blueprints.articles.models import Article
from blueprints.app import db

comments_bp = Blueprint("comments_bp", __name__, template_folder="templates")

def comment_page_context(comments):
    users = User.query.all()
    user_lookup = {user.uid: user.username for user in users}
    return {"comments": comments, 
            "user_lookup": user_lookup}

@comments_bp.route("/display_comments/<int:aid>")
def display_comments(aid):
    article = Article.query.get_or_404(aid)
    comments = Comment.query.filter_by(aid_fk=aid).all()
    return render_template("comments/index.html", aid=aid, article=article, **comment_page_context(comments))

@comments_bp.route("add_comment/<int:aid>", methods=["POST"])
@login_required
def add_comment(aid):
    content= request.form.get("content")
    if not content: return redirect(url_for("comments_bp.display_comments",aid=aid))
    comment= Comment(comment_content=content,uid_fk= current_user.uid, aid_fk=aid)
    db.session.add(comment)
    db.session.commit()
    return redirect(url_for("comments_bp.display_comments",aid=aid))

@comments_bp.route("edit_comment/<int:com_id>", methods=["Get","POST"])
@login_required
def edit_comment(com_id):
    comment= Comment.query.filter_by(comment_id=com_id).first_or_404()
    if request.method=="POST":
        content= request.form.get("content")
        comment.comment_content= content
        db.session.commit()
        return redirect(url_for("comments_bp.display_comments", aid=comment.aid_fk))
    return render_template("comments/edit_comments.html", comment=comment)

@comments_bp.route("delete_comment/<int:com_id>", methods=["POST"])
@login_required
def delete_comment(com_id):
    comment= Comment.query.filter_by(comment_id=com_id).first_or_404()
    aid= comment.aid_fk
    db.session.delete(comment)
    db.session.commit()
    return redirect(url_for("comments_bp.display_comments", aid=aid))
    
