from dataBase import Base , engine 
from Models.Habit import Habit
from Models.User import User 
from Models.HabitEntries import HabitEntry

# Basically Calling the method that will convert all the python 
# classes into SQL tables 
Base.metadata.create_all(bind = engine  ) 