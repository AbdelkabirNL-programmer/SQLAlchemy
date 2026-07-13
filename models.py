from sqlalchemy import Column ,Integer, String, Boolean, Time
from database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)
    admin = Column(Boolean)


class Prayer(Base):
    __tablename__ = "prayers"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    time = Column(Time)