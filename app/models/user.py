from peewee import Model, CharField, IntegerField, AutoField, TextField, BooleanField, DateTimeField, ForeignKeyField
from app.database import database
from enum import Enum 


 
class BaseModel(Model):
    class Meta:
        database = database


class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    email = CharField(max_length=200)
    age = IntegerField(null=True)

    class Meta:
        table_name = "users"


