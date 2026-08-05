from fastapi import APIRouter, Depends,status,Response
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.case_create import CaseCreate, CaseResponse,CaseListResponse
from app.services.case_service import CaseService,CaseUpdate
from typing import List,Optional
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

from typing import Optional

@router.get("/", response_model=CaseListResponse)
def get_all_cases(
    fir_number: Optional[str] = None,
    police_station_id: Optional[int] = None,
    case_status_id: Optional[int] = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    return CaseService.get_all_cases(
        db,
        fir_number,
        police_station_id,
        case_status_id,
        page,
        limit,
    )
@router.get("/{case_id}", response_model=CaseResponse)
def get_case(
    case_id: int,
    db: Session = Depends(get_db),
):
    return CaseService.get_case(db, case_id)

@router.put("/{case_id}", response_model=CaseResponse)
def update_case(
    case_id: int,
    updated_case: CaseUpdate,
    db: Session = Depends(get_db),
):
    return CaseService.update_case(
        db,
        case_id,
        updated_case,
    )
    
@router.delete("/{case_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_case(case_id : int, db : Session = Depends(get_db)):
    CaseService.delete_case(db,case_id=case_id)
