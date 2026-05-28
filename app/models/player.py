from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Player(Base):
    __tablename__ = "players"

    # PUUID - единственный стабильный идентификатор (Riot ID меняется)
    puuid: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )

    game_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
        index=True,
    )

    tag_line: Mapped[str] = mapped_column(
        String,
        nullable=False,
        index=True,
    )