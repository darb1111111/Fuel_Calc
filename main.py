from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi import Request
from services import calculate_volume_petrol, calculate_volume_diesel, get_calculation_history
from schemas import FuelRequest
from db import engine, Base
import models
from sqlalchemy.orm import Session
from fastapi import Depends
from db import get_db
from models import Calculation


app = FastAPI()



Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


templates = Jinja2Templates(directory="templates")

@app.get("/")
async def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.get("/history")
async def history(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="history.html"
    )

@app.post("/calculate")
def calculate(data: FuelRequest, db: Session = Depends(get_db)):

    if data.fuel == "petrol":
        return calculate_volume_petrol(data, db)
    else:
        return calculate_volume_diesel(data, db)
    

@app.get("/api/history/{user_uuid}")
def get_history(user_uuid: str, db: Session = Depends(get_db)):
    calculations = get_calculation_history(db, user_uuid)
    return get_calculation_history(
        db,
        user_uuid
    )