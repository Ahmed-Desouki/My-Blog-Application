from blueprints.app import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    uid= db.Column(db.Integer, primary_key=True)
    username= db.Column(db.String(100), nullable=False)
    password= db.Column(db.String(200), nullable=False)
    email= db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f"<Hello: {self.username}>"

    def get_id(self):
        return str(self.uid)