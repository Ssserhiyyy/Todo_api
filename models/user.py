from database import db
from passlib.hash import pbkdf2_sha256 

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)  
    password = db.Column(db.String(120), nullable=False)
    
    todos = db.relationship('Todo', backref='owner', lazy=True)

    def set_password(self, raw_password):
        self.password = pbkdf2_sha256.hash(raw_password)

    def check_password(self, raw_password):
        return pbkdf2_sha256.verify(raw_password, self.password)