from sqlalchemy import Index, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import AppModel


class __MODEL__(AppModel):
    name: Mapped[str] = mapped_column(String(32))

    # Names that differ only in capitals are the same name.
    __table_args__ = (Index(None, func.lower(name), unique=True),)
