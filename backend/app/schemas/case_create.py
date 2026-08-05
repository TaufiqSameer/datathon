from datetime import date,datetime;
from typing import Optional;

from pydantic import BaseModel,ConfigDict;
from typing import List
class CaseCreate(BaseModel):
    fir_number: str
    crime_registered_date: date
    police_person_id: int
    police_station_id: int
    gravity_offence_id: int
    crime_major_head_id: int
    crime_minor_head_id: int
    case_status_id: int
    court_id: Optional[int] = None
    incident_from_date: Optional[datetime] = None
    incident_to_date: Optional[datetime] = None
    info_received_ps_date: Optional[datetime] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    brief_facts: Optional[str] = None
    
class CaseResponse(CaseCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CaseListResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List[CaseResponse]

class CaseUpdate(CaseCreate):
    pass