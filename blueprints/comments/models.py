from blueprints.app import db

class Comment(db.Model):
    comment_id = db.Column(db.Integer, primary_key=True)
    comment_content = db.Column(db.Text, nullable=False)
    aid_fk = db.Column(db.Integer, db.ForeignKey("article.aid"), nullable=False)
    uid_fk = db.Column(db.Integer, db.ForeignKey("user.uid"), nullable=False)
