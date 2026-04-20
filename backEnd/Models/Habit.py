from dataBase import Base
from sqlalchemy import ForeignKey ,  Column , Integer , String , Boolean , Float , DateTime
from datetime import datetime  , timezone 

class Habit(Base):
    __tablename__ = "habits"
    habitId = Column(Integer , primary_key = True , autoincrement = True )
    userId  = Column (Integer , ForeignKey("users.userId") , nullable = False  )
    habitName = Column(String , nullable = False )
    habitType = Column(String  , nullable =False ) # having this column as datatype string  gives flexibility when adding more Habit Types later on 
    habitGoal = Column (Float , nullable = True )
    createdAt = Column(DateTime ,default =  lambda : datetime.now(timezone.utc ))
