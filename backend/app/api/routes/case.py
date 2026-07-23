from fastapi import APIRouter, Depends,status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.case_create import CaseCreate, CaseResponse
from app.services.case_service import CaseService

router = APIRouter(
    prefix="/cases",
    tags=["Cases"],
)

@router.post("/", response_model=CaseResponse,status_code=status.HTTP_201_CREATED)
def create_case(
    case: CaseCreate,
    db: Session = Depends(get_db),
):
    return CaseService.create_case(db, case)