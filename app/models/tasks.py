from peewee import AutoField, CharField, TextField,BooleanField, DateTimeField, ForeignKeyField
from app.models.user import BaseModel, User
import datetime



class Task(BaseModel):
    id = AutoField()
    title = CharField(max_length=500)
    description = TextField(null=True)
    completed = BooleanField(default=False)
    due_date = DateTimeField(null=True)
    created_at = DateTimeField(default=datetime.datetime.utcnow)
    owner = ForeignKeyField(User, backref="tasks", on_delete="CASCADE")

    class Meta:
        table_name = "tasks"
