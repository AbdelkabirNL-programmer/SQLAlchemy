from fastapi import FastAPI, Depends
from database import SessionLocal, engine, Base
from sqlalchemy.orm import Session
from models import User, Prayer
from datetime import time



app = FastAPI()

Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.post("/users")
def create_user(
    name:str,
    age:int,
    admin:bool,
    db:Session = Depends(get_db),
):
    user = User(
        name=name,
        age=age,
        admin=admin
    ) 
    
    

    db.add(user)
    db.commit()
    db.refresh(user)
    

    return user


@app.delete("/delete_user/{id}")
def delete_user(id:int, db:Session=Depends(get_db)):

    users = db.query(User).filter(User.id == id).first()
    db.delete(users)
    db.commit()
    return users




@app.post("/prayers")
def create_prayer(
    name:str,
    time:time,
    db:Session = Depends(get_db)
):
    prayer = Prayer(
        name=name,
        time=time
    )

    db.add(prayer)
    db.commit()
    db.refresh(prayer)

    return prayer


@app.delete("/delete_prayer/{id}")
def delete_prayer(id:int, db:Session = Depends(get_db)):
    prayers = db.query(Prayer).filter(Prayer.id == id).first()
    db.delete(prayers)
    db.commit()

    return prayers
