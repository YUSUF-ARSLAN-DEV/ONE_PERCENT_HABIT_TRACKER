from dotenv import load_dotenv
import os 
from sqlalchemy import create_engine 
from sqlalchemy.orm import  declarative_base , sessionmaker 

load_dotenv() # loads all .env variables 

DATA_BASE_URL = os.getenv("DATA_BASE_URL") 

# an engine contains the URL 
engine = create_engine(DATA_BASE_URL , connect_args = {"sslmode":"require"} )

# A session is binded to an engine 

sessionLocal = sessionmaker(bind = engine )

# Creating the Base class which all classes are gonna inherit from 
Base = declarative_base()  


