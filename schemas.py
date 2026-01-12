from marshmallow import Schema, fields

class TodoSchema(Schema):
    id = fields.Int(dump_only=True)  
    title = fields.Str(required=True)
    completed = fields.Bool()
