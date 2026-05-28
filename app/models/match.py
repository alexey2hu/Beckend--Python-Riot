from sqlalchemy import String, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Match(Base):
    __tablename__ = "matches"

    match_id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )

    queue_id: Mapped[int] = mapped_column(Integer)

    game_duration: Mapped[int] = mapped_column(Integer)

    patch: Mapped[str] = mapped_column(String)

    raw_json: Mapped[dict] = mapped_column(JSON)

    participants = relationship(
        "MatchParticipant",
        back_populates="match",
    )