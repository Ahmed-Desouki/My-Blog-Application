from blueprints.app import db
from flask_login import UserMixin


class Article(db.Model, UserMixin):
    aid = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(255))
    uid_fk = db.Column(db.Integer, db.ForeignKey("user.uid"), nullable=False)
    cid_fk = db.Column(db.Integer, db.ForeignKey("category.cid"), nullable=False)
