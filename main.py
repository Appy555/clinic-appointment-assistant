from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import Doctor
from security import verify_api_key

app = FastAPI(title="Clinic Backend",
              dependencies=[Depends(verify_api_key)],)
         

@app.get("/")
def home():
    return {"message":"Clinic backend is running"}

doctors = [
    {
        "id": 1,
        "name": "Dr. Sharma",
        "speciality":"Dentist",
    },
    {
        "id": 2,
        "name": "Dr. Khan",
        "speciality": "General Physician", 
    },
]

@app.get("/doctors")
def get_doctors(db: Session = Depends(get_db)):
    doctors = db.scalars(
        select(Doctor).order_by(Doctor.id)
    ).all()

    return {
        "doctors": [
            {
                "id": doctor.id,
                "name": doctor.name,
                "speciality": doctor.speciality,
            }
            for doctor in doctors
        ]
    }

@app.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: int):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            return doctor

    raise HTTPException(
        status_code=404,
        detail="Doctor not found",
    )

class DoctorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    speciality: str = Field(min_length=1, max_length=100)

@app.post("/doctors", status_code=201)
def create_doctor(data: DoctorCreate):
    new_doctor = {
        "id": max((doctor["id"] for doctor in doctors), default=0) + 1,
          "name": data.name,
        "speciality": data.speciality,
    }

    doctors.append(new_doctor)

    return new_doctor

@app.put("/doctors/{doctor_id}")
def update_doctor(doctor_id: int, data: DoctorCreate):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            doctor["name"] = data.name
            doctor["speciality"] = data.speciality
            return doctor

    raise HTTPException(
        status_code=404,
        detail="Doctor not found",
    )

@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int):
    for index, doctor in enumerate(doctors):
        if doctor["id"] == doctor_id:
            deleted_doctor = doctors.pop(index)

            return {
                "message": "Doctor deleted successfully",
                "doctor": deleted_doctor,
            }

    raise HTTPException(
        status_code=404,
        detail="Doctor not found",
    )
    


