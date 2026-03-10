from pydantic import BaseModel
from datetime import datetime


# input validation class
class InputValUser(BaseModel):
    name : str


# output validation class
class OutputValUser(InputValUser):
    id : int
    created_at : datetime
    class Config:
        from_attributes = True