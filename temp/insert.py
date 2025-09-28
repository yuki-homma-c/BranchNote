import json
import datetime
from register import BaseModel


def create_manual(
    manual_id: str,
    manual_name: str,
    description: str = "",
    tags: list[str] = None,
    nodes: dict = None,
):
    """
    新しいマニュアルを登録する関数
    """

    if tags is None:
        tags = []
    if nodes is None:
        nodes = {}

    now = datetime.datetime.now().isoformat()

    manual = BaseModel.create(
        id=manual_id,
        manual_name=manual_name,
        description=description,
        tags=json.dumps(tags, ensure_ascii=False),
        nodes=json.dumps(nodes, ensure_ascii=False),
        created_at=now,
        updated_at=now,
    )

    return manual
