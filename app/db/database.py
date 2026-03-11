import os
from peewee import MySQLDatabase
from dotenv import load_dotenv

load_dotenv()

database = MySQLDatabase(
   os.getenv("DB_NAME"),
   host=os.getenv("DB_HOST"),
   port=int(os.getenv("DB_PORT", 3306)),
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD") 
)