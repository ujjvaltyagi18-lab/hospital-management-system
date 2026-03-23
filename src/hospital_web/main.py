from fastapi import FastAPI, Depends
from sqlmodel import Session
from .model import Address, Hospital, Patient, Department, Doctor, Appointment, Room, discount, Category,  Medicine, Billing, Checkup, Staff, Salary, Ambulance, Prescription, Admission
from .database import get_session


app=FastAPI()


@app.post("/Address/")
def create_Address(address: Address, session: Session=Depends(get_session)):
  session.add(address)
  session.commit()
  session.refresh(address)
  return address


@app.post("/Hospital/")
def create_Hospital(hospital: Hospital, session: Session=Depends(get_session)):
  session.add(hospital)
  session.commit()
  session.refresh(hospital)
  return hospital


@app.post("/Patients/")
def create_Patient(patient: Patient, session: Session=Depends(get_session)):
  session.add(patient)
  session.commit()
  session.refresh(patient)
  return patient


@app.post("/Doctors/")
def create_Doctor(doctor: Doctor, session: Session=Depends(get_session)):
  session.add(doctor)
  session.commit()
  session.refresh(doctor)
  return doctor


@app.post("/Departments/")
def create_Department(department: Department, session: Session=Depends(get_session)):
  session.add(department)
  session.commit()
  session.refresh(department)
  return department


@app.post("/Appointments/")
def create_Appointment(appointment: Appointment, session: Session=Depends(get_session)):
  session.add(appointment)
  session.commit()
  session.refresh(appointment)
  return appointment


@app.post("/Rooms/")
def create_Room(room: Room, session: Session=Depends(get_session)):
  session.add(room)
  session.commit()
  session.refresh(room)
  return room


@app.post("/discounts/")
def create_discount(Discount: discount, session: Session=Depends(get_session)):
  session.add(Discount)
  session.commit()
  session.refresh(Discount)
  return Discount


@app.post("/Categorys/")
def create_category(category: Category, session: Session=Depends(get_session)):
  session.add(category)
  session.commit()
  session.refresh(category)
  return category


@app.post("/Medicines/")
def create_Medicine(medicine: Medicine, session: Session=Depends(get_session)):
  session.add(medicine)
  session.commit()
  session.refresh(medicine)
  return medicine


@app.post("/Billings/")
def create_Billing(billing: Billing, session: Session=Depends(get_session)):
  session.add(billing)
  session.commit()
  session.refresh(billing)
  return billing


@app.post("/Checkups/")
def create_Checkup(checkup: Checkup, session: Session=Depends(get_session)):
  session.add(checkup)
  session.commit()
  session.refresh(checkup)
  return checkup


@app.post("/Staffs/")
def create_Staff(staff: Staff, session: Session=Depends(get_session)):
  session.add(staff)
  session.commit()
  session.refresh(staff)
  return staff


@app.post("/Salary/")
def create_Salary(salary: Salary, session: Session=Depends(get_session)):
  session.add(salary)
  session.commit()
  session.refresh(salary)
  return salary


@app.post("/Ambulance/")
def create_Ambulance(ambulance: Ambulance, session: Session=Depends(get_session)):
  session.add(ambulance)
  session.commit()
  session.refresh(ambulance)
  return ambulance


@app.post("/Prescription/")
def create_Prescription(prescription: Prescription, session: Session=Depends(get_session)):
  session.add(prescription)
  session.commit()
  session.refresh(prescription)
  return prescription


@app.post("/Admission/")
def create_Admission(admission: Admission, session: Session=Depends(get_session)):
  session.add(admission)
  session.commit()
  session.refresh(admission)
  return admission