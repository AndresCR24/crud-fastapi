from models import Customer, CustomerCreate
from db 

db_customer: list[Customer] = []
@app.post("/custumers", response_model=Customer)
async def create_customer(customer_data: CustomerCreate, session: SessionDep):
    customer = Customer.model_validate(customer_data.model_dump())
    session.add(customer)
    session.commit()
    session.refresh(customer)

    customer.id = len(db_customer) + 1
    db_customer.append(customer)
    return customer

@app.get("/custumers", response_model=list[Customer])
async def list_customers(session: SessionDep):
    return session.exec(select(Customer)).all()

@app.get("/customers/{customer_id}", response_model=Customer)
async def read_customer(customer_id: int, session: SessionDep):
    customer_bd = session.get(Customer, customer_id)
    if not customer_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return customer_bd

@app.patch("/customers/{customer_id}", response_model=Customer, status_code=status.HTTP_201_CREATED)
async def read_customer(customer_id: int, session: SessionDep, customer_data: CustomerUpdate):
    customer_bd = session.get(Customer, customer_id)
    if not customer_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    customar_data_dict = customer_data.model_dump(exclude_unset=True)
    customer_bd.sqlmodel_update(customar_data_dict)
    session.add(customer_bd)
    session.commit()
    session.refresh(customer_bd)
    return customer_bd

@app.delete("/customers/{customer_id}")
async def delete_customer(customer_id: int, session: SessionDep):
    customer_bd = session.get(Customer, customer_id)
    if not customer_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    session.delete(customer_bd)
    session.commit()
    return {"detail": "ok"}

