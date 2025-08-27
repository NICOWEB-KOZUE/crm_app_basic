import os
from dotenv import load_dotenv
from playhouse.db_url import connect
from peewee import Model, IntegerField, CharField


load_dotenv(override=True)

# データーベース接続
db = connect(
    os.environ.get("DATABASE", "sqlite:///db.sqlite")
)

# 接続NGの場合はメッセージを表示
if not db.connect():
    print("接続NG")
    exit()


class User(Model):
    """User Model"""

    id = IntegerField(primary_key=True)
    name = CharField()
    age = IntegerField()

    class Meta:
        database = db
        table_name = "users"


db.create_tables([User])
