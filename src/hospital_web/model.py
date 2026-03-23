from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, date


class Address(SQLModel, table=True):
  id: int | None = Field(primary_key=True)
  city: str | None=Field(default=None)
  country: str | None=Field(default=None)
  state: str | None=Field(default=None)
  pincode: int | None=Field(default=None)
  latitude: float | None=Field(default=None)
  longitude: float | None=Field(default=None)


class Hospital(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone: int | None=Field(default=None)
  email: str | None=Field(default=None)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None = Relationship()


class Patient(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  gender: str | None=Field(default=None)
  dob: datetime | None=Field(default=None)
  phone: int | None=Field(default=None)
  email: str | None=Field(default=None)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None = Relationship()
  blood_group: str | None=Field(default=None)
  registration_date: datetime | None=Field(default=None)


class Department(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None = Relationship()


class  Doctor(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  gender: str | None=Field(default=None)
  specialization: str | None=Field(default=None)
  phone: int | None=Field(default=None)
  email: str | None=Field(default=None)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None=Relationship()
  department_id: int | None=Field(default=None, foreign_key="department.id")
  department: Department | None= Relationship()


class Appointment(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  doctor_id: int | None=Field(default=None, foreign_key="doctor.id")
  doctor: Doctor | None= Relationship()
  patient_id: int | None=Field(default=None, foreign_key="patient.id")
  patient: Patient | None= Relationship()
  appointment_date: datetime | None=Field(default=None)
  appointment_time: datetime | None=Field(default=None)
  status: str | None=Field(default=None)


class Room(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  room_number: int | None=Field(default=None)
  room_type: str | None=Field(default=None)
  status: str | None=Field(default=None)


class discount(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  patient_id: int | None=Field(default=None, foreign_key="patient.id")
  patient: Patient | None= Relationship()
  doctor_id: int | None=Field(default=None, foreign_key="doctor.id")
  doctor: Doctor | None= Relationship()
  discount_percentage: float | None=Field(default=None)


class Category(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)


class Medicine(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  patient_id: int | None=Field(default=None, foreign_key="patient.id")
  patient: Patient | None= Relationship()
  doctor_id: int | None=Field(default=None, foreign_key="doctor.id")
  doctor: Doctor | None= Relationship()
  category_id: int | None=Field(default=None, foreign_key="category.id")
  category: Category | None= Relationship()
  price: int | None=Field(default=None)
  discount_id: int | None=Field(default=None, foreign_key="discount.id")
  discount: discount | None= Relationship()
  stock_quantity: str | None=Field(default=None)
  expiry_date: date | None=Field(default=None)


class Billing(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  patient_id: int | None=Field(default=None, foreign_key="patient.id")
  patient: Patient | None= Relationship()
  doctor_id: int | None=Field(default=None, foreign_key="doctor.id")
  doctor: Doctor | None= Relationship()
  appointment_id: int | None=Field(default=None)
  medicine_id: int | None=Field(default=None, foreign_key="medicine.id")
  medicine: Medicine | None= Relationship()
  total_amount: int | None=Field(default=None)
  payment_method: str | None=Field(default=None)
  payment_status: str | None=Field(default=None)
  bill_date: date | None=Field(default=None)


class Checkup(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  patient_id: int | None=Field(default=None, foreign_key="patient.id")
  patient: Patient | None= Relationship()
  doctor_id: int | None=Field(default=None, foreign_key="doctor.id")
  doctor: Doctor | None= Relationship()
  test_name: str | None=Field(default=None)
  test_date: date | None=Field(default=None)
  result: str | None=Field(default=None)
  status: str | None=Field(default=None)
 

class Staff(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone: int | None=Field(default=None)
  email: str | None=Field(default=None)
  duty_time: datetime | None= Field(default=None)


class Salary(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  salary: int | None=Field(default=None)
  staff_id: int | None=Field(default=None, foreign_key="staff.id")
  staff: Staff | None= Relationship()


class Ambulance(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  number: int | None=Field(default=None)
  driver_name: str | None=Field(default=None)
  phone: str | None=Field(default=None)
  status: str | None=Field(default=None)

class Prescription(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    patient: int = Field(foreign_key="patient.id")
    doctor: int = Field(foreign_key="doctor.id")
    date: datetime

class Admission(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    patient: int = Field(foreign_key="patient.id")
    room: int = Field(foreign_key="room.id")
    admission_date: datetime
    discharge_date: datetime | None = None