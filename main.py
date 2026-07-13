from fastapi import FastAPI, Depends, status, HTTPException
from database import get_db, Base, engine
from sqlalchemy.orm import Session
from schemas import Createteams
from services import (
    create_team_service,
    get_all_service,
    get_by_id_team,
    update_team_service,
    delete_team_service,
    search_team_service
    )

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return{
        "message":"Chương trình đang chạy "
    }

@app.post("/teams", status_code=status.HTTP_201_CREATED)
def create_teams(new_team : Createteams, db: Session = Depends(get_db) ):
    team = create_team_service(db, new_team)
    return{
        "message":"Success",
        "data": team
    }

@app.get("/teams/search")
def search_team(group_name: str, db: Session = Depends(get_db)):
    list_team = search_team_service(db, group_name)
    return{
        "mesage":"tìm kiêm theo bảng đấu thành công",
        "data": list_team
    }
    
@app.get("/teams")
def get_all_team(db: Session = Depends(get_db)):
    list_team = get_all_service(db)
    return {
        "message":"Lấy danh sách thành công",
        "data": list_team
    }
    
@app.get("/teams/{team_id}")
def get_team(team_id: int , db: Session = Depends(get_db)):
    team = get_by_id_team(db, team_id)
    if team is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Không tìm thấy đội Tuyển"
        )
    return{
        "mesage":"thêm thành công id",
        "data": team
    }

@app.put("/teams/{team_id}")
def update_team(team_id: int, update_team: Createteams, db: Session = Depends(get_db)):
    team = update_team_service(db, team_id, update_team)
    if team is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Không tìm thấy đội Tuyển"
        )
    return{
        "mesage":"cập nhật thành công id",
        "data": team
    }
    
@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):
    team = delete_team_service(db, team_id)
    if team is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Không tìm thấy đội Tuyển"
        )
    return{
        "mesage":"xóa thành công id",
        "data": team
    }


