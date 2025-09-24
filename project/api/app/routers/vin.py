import httpx
from fastapi import APIRouter, HTTPException

router = APIRouter()
VPIC = "https://vpic.nhtsa.dot.gov/api/vehicles/decodevinvaluesextended/{vin}?format=json"

def check_digit(vin: str) -> bool:
    vin = vin.upper()
    if len(vin) != 17: return False
    translit = {**{str(i):i for i in range(10)}, **{c:v for c,v in zip(
        "ABCDEFGHJKLMNPRSTUVWXYZ",
        [1,2,3,4,5,6,7,8,1,2,3,4,5,7,8,9,2,3,4,5,6,7,8,9])}}
    weights = [8,7,6,5,4,3,2,10,0,9,8,7,6,5,4,3,2]
    total=0
    for i,ch in enumerate(vin):
        if ch not in translit: return False
        total += translit[ch]*weights[i]
    remainder = total % 11
    check = 'X' if remainder==10 else str(remainder)
    return vin[8]==check

@router.get("/{vin}")
async def decode_vin(vin: str):
    if not check_digit(vin):
        raise HTTPException(status_code=400, detail="Invalid VIN (check digit failed)")
    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.get(VPIC.format(vin=vin))
        r.raise_for_status()
        return r.json()
