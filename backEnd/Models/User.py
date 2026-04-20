from dataBase import Base
from sqlalchemy import ForeignKey ,  Column , Integer , String , Boolean , Float , DateTime
from datetime import datetime  , timezone 

class User(Base): 
    __tablename__ = "users"
    userId = Column( Integer , primary_key = True , autoincrement = True  ) 
    userName = Column (String , unique = True , nullable = False  )
    password = Column (String , nullable = False  )
    firstName = Column(String , nullable = False  )
    lastName = Column(String , nullable = False  )

    # so we use lambda so that sqlalchemy would call this method every time  a new row is created instead of reusing the same value generated from 
    # the first call 
    accountCreationDate = Column(DateTime , default = lambda : datetime.now(timezone.utc) ) 

