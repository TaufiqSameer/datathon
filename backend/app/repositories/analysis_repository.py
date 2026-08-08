from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db.models.case_master import CaseMaster

class AnalyticsRepository:

    @staticmethod
    def get_summary(db: Session):

        total_cases = db.query(
            func.count(CaseMaster.id)
        ).scalar()

        return total_cases