from schemas import FuelRequest
from sqlalchemy.orm import Session
from models import Calculation

def calculate_volume_petrol(data: FuelRequest, db: Session, k: float = 0.0011):
    delta_v = data.v * k * (data.t2 - data.t1)
    final_volume = data.v + delta_v
    calc = Calculation(
        uuid=data.user_uuid,
        fuel=data.fuel,
        v=data.v,
        start_temp=data.t1,
        end_temp=data.t2,
        delta_volume=delta_v,
        final_volume=final_volume,
    )

    db.add(calc)
    db.commit()
    db.refresh(calc)

    return {
        "изменение объема": delta_v,
        "конечный объем": final_volume
    }

def calculate_volume_diesel(data: FuelRequest, db: Session, k: float = 0.00089):
    delta_v = data.v * k * (data.t2 - data.t1)
    final_volume = data.v + delta_v

    calc = Calculation(
        uuid=data.user_uuid,
        fuel=data.fuel,
        v=data.v,
        start_temp=data.t1,
        end_temp=data.t2,
        delta_volume=delta_v,
        final_volume=final_volume,
    )

    db.add(calc)
    db.commit()
    db.refresh(calc)

    return {
        "изменение объема": delta_v,
        "конечный объем": final_volume
    }

def get_calculation_history(db: Session, user_uuid: str):
    calculations = db.query(Calculation).filter(Calculation.uuid == user_uuid).all()
    return calculations