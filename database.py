from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///workforce.db", echo=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    skill = Column(String)
    availability = Column(String)

Base.metadata.create_all(bind=engine)

# Seed data (first run)
def seed_data():
    db = SessionLocal()
    if db.query(Employee).count() == 0:
        db.add_all([
            Employee(name="John", skill="backend", availability="available"),
            Employee(name="Alice", skill="frontend", availability="busy"),
            Employee(name="Bob", skill="backend", availability="available")
        ])
        db.commit()
    db.close()