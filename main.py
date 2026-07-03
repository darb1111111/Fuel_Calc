from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi import Request

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Petrol(BaseModel):
    v: float
    t1: float
    t2: float


templates = Jinja2Templates(directory="templates")


@app.get("/")
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

def calculate_volume_petrol(petrol: Petrol, k: float = 0.0011):
    delta_v = petrol.v * k * (petrol.t1 - petrol.t2)
    final_volume = petrol.v - delta_v
    return {"изменение объема": delta_v, "конечный объем": final_volume}


def calculate_volume_diesel(petrol: Petrol, k: float = 0.00089):
    delta_v = petrol.v * k * (petrol.t1 - petrol.t2)
    final_volume = petrol.v - delta_v
    return {"изменение объема": delta_v, "конечный объем": final_volume}

@app.post("/calculate_petrol")
def calculate_petrol(petrol: Petrol):
    return calculate_volume_petrol(petrol)

@app.post("/calculate_diesel")
def calculate_diesel(petrol: Petrol):
    return calculate_volume_diesel(petrol)

