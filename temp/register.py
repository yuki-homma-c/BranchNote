from peewee import Model, CharField, TextField
from playhouse.db_url import connect


db = connect("sqlite:///manual.db")


class BaseModel(Model):
    class Meta:
        database = db
        table_name = "manuals"

    id = CharField(primary_key=True)
    manual_name = CharField()
    description = TextField(null=True)
    tags = TextField(default=[])  # JSON形式で保存
    nodes = TextField(default={})  # JSON形式で保存
    created_at = CharField()
    updated_at = CharField()


def init_db():
    db.connect()
    db.create_tables([BaseModel])
