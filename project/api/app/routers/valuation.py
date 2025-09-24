from fastapi import APIRouter
from pydantic import BaseModel
from app.services.valuation import ValuationInput, value_vehicle
router=APIRouter()
class ValReq(BaseModel):
    year:int; make:str; model:str; trim:str|None=None; mileage:int; zipcode:str="00000"; findings:list[dict]=[]
@router.post("")
async def price(req: ValReq):
    v=ValuationInput(**req.model_dump()); return value_vehicle(v)
