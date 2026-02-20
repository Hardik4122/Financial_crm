from sqlalchemy import create_engine, Column, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///leads.db")
Base = declarative_base()

class LeadDB(Base):
    __tablename__ = "leads"

    email = Column(String, primary_key=True)
    name = Column(String)
    phone = Column(String)
    income_range = Column(String)
    goals = Column(String)
    risk_profile = Column(String)

Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
