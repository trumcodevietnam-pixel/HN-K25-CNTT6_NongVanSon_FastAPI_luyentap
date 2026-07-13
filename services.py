from sqlalchemy.orm import Session
from schemas import Createteams
from models import TeamModel

def create_team_service(db: Session, new_team: Createteams):
    team = TeamModel(**new_team.model_dump())
    db.add(team)
    db.commit()
    db.refresh(team)
    return team

def get_all_service(db: Session):
    list_team = db.query(TeamModel).all()  
    return list_team 

def get_by_id_team(db: Session, team_id : int):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    return team

def update_team_service(db: Session, team_id: int, update_team: Createteams):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team is None:
        return None
    team.group_name = update_team.group_name
    team.coach_name = update_team.coach_name
    team.country_name = update_team.country_name
    team.points = update_team.points
    db.commit()
    db.refresh(team)
    return team

def delete_team_service(db: Session, team_id: int):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team is None:
        return None
    db.delete(team)
    db.commit()
    return team

def search_team_service(db: Session, group_name: str):
    list_team = db.query(TeamModel).filter(TeamModel.group_name.like(f"{group_name}")).all()
    return list_team