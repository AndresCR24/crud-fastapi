import zoneinfo
from datetime import datetime

from fastapi import FastAPI, HTTPException, status
from db import SessionDep, create_all_tables
from models import Customer, Transaction, Invoice, CustomerCreate, CustomerUpdate
from sqlmodel import select
app = FastAPI(lifespan=create_all_tables)

@app.get("/")
async def root():
    return {"message": "Hello World"}

country_timezones = {
    "CO": "America/Bogota",
    "MX": "Americca/Mexico_City",
    "AR": "America/Argentina/Buenos_Aires",
    "BR": "America/Sao_Pablo",
    "PE": "America/Lima"
}
@app.get("/time/{iso_code}")
async def time(iso_code: str):
    iso = iso_code.upper()
    timezone_str = country_timezones.get(iso)
    tz = zoneinfo.ZoneInfo(timezone_str)

    return {"time": datetime.now(tz)}


@app.post("/transactions")
async def create_transactions(transaction_data: Transaction):
    return transaction_data

@app.post("/invoices")
async def create_invoices(invoice_data: Invoice):
    return invoice_data
