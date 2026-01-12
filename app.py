from flask import Flask
from flask_jwt_extended import JWTManager 
from database import db
from models.user import User
from models.todo import Todo
from routes.auth import auth_bp
from routes.todo import todo_bp


app = Flask(__name__)

app.config['JWT_SECRET_KEY'] = 'jwt-secret-key'  
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
jwt = JWTManager(app)  

app.register_blueprint(auth_bp)
app.register_blueprint(todo_bp)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)