from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.todo import Todo
from schemas import TodoSchema  

todo_bp = Blueprint('todo', __name__)

todo_schema = TodoSchema()           
todos_schema = TodoSchema(many=True)  

@todo_bp.route('/todos', methods=['GET'])
@jwt_required()
def get_todos():
    current_user_id = get_jwt_identity()
    todos = Todo.query.filter_by(user_id=current_user_id).all()
    
    return todos_schema.dump(todos)  

@todo_bp.route('/todos', methods=['POST'])
@jwt_required()
def create_todo():
    current_user_id = get_jwt_identity()
    json_data = request.get_json()
    
    errors = todo_schema.validate(json_data)
    if errors:
        return errors, 400

    new_todo = Todo(title=json_data['title'], user_id=current_user_id)
    db.session.add(new_todo)
    db.session.commit()
    
    return todo_schema.dump(new_todo), 201
 
@todo_bp.route('/todos/<int:todo_id>', methods=['PUT'])
@jwt_required()
def update_todo(todo_id):
    current_user_id = get_jwt_identity()
    
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user_id).first()

    if not todo:
        return {"message": "Todo not found"}, 404

    json_data = request.get_json()
    
    errors = todo_schema.validate(json_data, partial=True)
    if errors:
        return errors, 400

    if 'title' in json_data:
        todo.title = json_data['title']
    if 'completed' in json_data:
        todo.completed = json_data['completed']

    db.session.commit()
    
    return todo_schema.dump(todo)

@todo_bp.route('/todos/<int:todo_id>', methods=['DELETE'])
@jwt_required()
def delete_todo(todo_id):
    current_user_id = get_jwt_identity()
    
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user_id).first()

    if not todo:
        return {"message": "Todo not found"}, 404

    db.session.delete(todo)
    db.session.commit()
    
    return {"message": "Todo deleted successfully"}, 200