from sqlalchemy.orm import Session

from app.db.models.case_master import CaseMaster
from app.schemas.case_create import CaseCreate,CaseUpdate
from typing import List

class CaseRepository:

    @staticmethod
    def create(db: Session, case: CaseCreate) -> CaseMaster:
        db_case = CaseMaster(**case.model_dump())

        db.add(db_case)

        db.commit()

        db.refresh(db_case)

        return db_case
    
    @staticmethod
    def get_all(db : Session) -> List[CaseMaster]:
        return db.query(CaseMaster).all()
    
    @staticmethod
    def get_by_id(db : Session,case_id : int)->CaseMaster | None :
        return db.get(CaseMaster,case_id);
    
    @staticmethod
    def update(db : Session,case_id : int,updated_case : CaseUpdate) -> CaseMaster | None :
        db_case = db.get(CaseMaster,case_id);
        
        if db_case is None:
            return None

        for key,value in updated_case.model_dump().items():
            setattr(db_case,key,value)
        db.commit()
        db.refresh(db_case)
        
        return db_case
    
    @staticmethod
    def delete(db: Session,case_id : int)->bool :
        db_case = db.get(CaseMaster,case_id)
        
        if db_case is None:
            return False

        db.delete(db_case)
        db.commit()
        
        return True
    