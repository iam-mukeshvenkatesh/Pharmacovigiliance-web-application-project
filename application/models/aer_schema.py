from pydantic import BaseModel
from typing import List, Optional


class Dosage(BaseModel):

    dose_number__v: Optional[int]
    dose_unit__v: Optional[str]
    firstadmin_idate__v: Optional[str]


class Product(BaseModel):

    product_reported__v: str
    drug_role__v: str
    case_product_dosage__v: Optional[List[Dosage]] = []


class AdverseEvent(BaseModel):

    event_reported__v: str
    event_country__v: str
    onset_idate__v: str


class Patient(BaseModel):

    patient_id_value__v: str
    gender_value__v: str
    dob_idate__v: str
    weight_value__v: Optional[float]
    weight_unit__v: Optional[str]
    height_value__v: Optional[float]
    height_unit__v: Optional[str]


class AERCase(BaseModel):

    patient: Patient
    products: List[Product]
    adverse_events: List[AdverseEvent]

