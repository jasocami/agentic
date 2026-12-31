from sqlalchemy import ForeignKey, Index, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import AppModel


class __MODEL__(AppModel):
    owner_id: Mapped[int] = mapped_column(ForeignKey("accounts_user.id"))
    name: Mapped[str] = mapped_column(String(32))

    # Names that differ only in capitals are the same name, within one owner.
    __table_args__ = (Index(None, "owner_id", func.lower(name), unique=True),)
