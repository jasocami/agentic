from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from apps.__APP__.models import __MODEL__
from apps.__APP__.schemas import __MODEL__Create, __MODEL__Update
from core.api_exceptions import __MODEL__NameExistsError, NotFoundError


def _get(db: Session, __ONE___id: int) -> __MODEL__:
    row = db.get(__MODEL__, __ONE___id)
    if row is None:
        raise NotFoundError("__ONE_TITLE__ not found.")
    return row


def _save(db: Session, row: __MODEL__) -> __MODEL__:
    db.add(row)
    try:
        db.commit()
    except IntegrityError as e:
        db.rollback()
        raise __MODEL__NameExistsError() from e
    db.refresh(row)
    return row


def get___MANY__(db: Session) -> list[__MODEL__]:
    return list(db.scalars(select(__MODEL__).order_by(__MODEL__.name)).all())


def create___ONE__(db: Session, schema: __MODEL__Create) -> __MODEL__:
    return _save(db, __MODEL__(name=schema.name))


def update___ONE__(db: Session, __ONE___id: int, schema: __MODEL__Update) -> __MODEL__:
    row = _get(db, __ONE___id)
    for field, value in schema.model_dump(exclude_unset=True).items():
        setattr(row, field, value)
    return _save(db, row)


def delete___ONE__(db: Session, __ONE___id: int) -> None:
    db.delete(_get(db, __ONE___id))
    db.commit()
