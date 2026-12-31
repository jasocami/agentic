from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from apps.items.models import Item
from apps.items.schemas import ItemCreate, ItemUpdate
from core.api_exceptions import ItemNameExistsError, NotFoundError


def _owned(db: Session, owner_id: int, item_id: int) -> Item:
    item = db.scalar(select(Item).where(Item.id == item_id, Item.owner_id == owner_id))
    if item is None:
        raise NotFoundError("Item not found.")
    return item


def _save(db: Session, item: Item) -> Item:
    db.add(item)
    try:
        db.commit()
    except IntegrityError as e:
        db.rollback()
        raise ItemNameExistsError() from e
    db.refresh(item)
    return item


def get_items(db: Session, owner_id: int) -> list[Item]:
    return list(db.scalars(select(Item).where(Item.owner_id == owner_id).order_by(Item.name)).all())


def create_item(db: Session, owner_id: int, schema: ItemCreate) -> Item:
    return _save(db, Item(owner_id=owner_id, name=schema.name))


def update_item(db: Session, owner_id: int, item_id: int, schema: ItemUpdate) -> Item:
    item = _owned(db, owner_id, item_id)
    for field, value in schema.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    return _save(db, item)


def delete_item(db: Session, owner_id: int, item_id: int) -> None:
    db.delete(_owned(db, owner_id, item_id))
    db.commit()
