from sqlalchemy import (
    String,
    Integer,
    Boolean,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base


class MatchParticipant(Base):
    __tablename__ = "match_participants"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    match_id: Mapped[str] = mapped_column(
        ForeignKey("matches.match_id")
    )

    # минимально полезная аналитика
    puuid: Mapped[str] = mapped_column(String)
    champion_name: Mapped[str] = mapped_column(String)
    team_position: Mapped[str] = mapped_column(String)
    kills: Mapped[int] = mapped_column(Integer)
    deaths: Mapped[int] = mapped_column(Integer)
    assists: Mapped[int] = mapped_column(Integer)
    win: Mapped[bool] = mapped_column(Boolean)
    total_damage_dealt: Mapped[int] = mapped_column(Integer)
    gold_earned: Mapped[int] = mapped_column(Integer)
    total_minions_killed: Mapped[int] = mapped_column(Integer)

    match = relationship(
        "Match",
        back_populates="participants",
    )