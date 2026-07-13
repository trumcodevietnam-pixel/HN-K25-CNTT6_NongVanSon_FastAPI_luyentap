from pydantic import BaseModel

class Createteams(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int