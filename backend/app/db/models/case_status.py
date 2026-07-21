from sqlalchemy import Column, Integer, String

from app.db.database import Base


class CaseStatus(Base):
    __tablename__ = "case_status"

    id = Column(Integer, primary_key=True)

    status = Column(String(50), nullable=False)