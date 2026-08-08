from sqlalchemy.orm import Session

from app.repositories.analysis_repository import AnalyticsRepository
from app.schemas.analytics import AnalyticsSummary


class AnalyticsService:

    @staticmethod
    def get_summary(db: Session):

        total_cases = AnalyticsRepository.get_summary(db)

        return AnalyticsSummary(
            total_cases=total_cases,
            open_cases=0,
            closed_cases=0,
        )