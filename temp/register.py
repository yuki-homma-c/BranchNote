from peewee import Model, CharField, TextField


class BaseModel(Model):
    class Meta:
        database = "sqlite:///manual.db"

    id = CharField(primary_key=True)
    manual_name = CharField()
    description = TextField(null=True)
    tags = TextField(default=[])  # JSON形式で保存
    nodes = TextField(default={})  # JSON形式で保存
    created_at = CharField()
    updated_at = CharField()
