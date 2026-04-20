from dataBase import Base
from sqlalchemy import ForeignKey ,  Column , Integer , String , Boolean , Float , DateTime
from datetime import datetime  , timezone 

class HabitEntry(Base) :
    __tablename__ = "habitentries" 
    entryId = Column(Integer , primary_key = True , autoincrement = True )
    habitId = Column(Integer , ForeignKey("habits.habitId"), nullable = False )
    entryTime = Column(DateTime , default = lambda : datetime.now(timezone.utc ) , nullable = False )
    valueNumerical = Column(Float , nullable = True )  
    valueBinary = Column (Boolean , nullable = True )

    
