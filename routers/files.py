from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
import os, shutil
from database import SessionLocal
from models import Project, File as DBFile, User
from auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/{project_id}/upload")
def upload_file(project_id: int, uploaded_file: UploadFile = File(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project = db.query(Project).filter(Project.id == project_id, Project.user_id == current_user.id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found or unauthorized")

    path = os.path.join(UPLOAD_DIR, uploaded_file.filename)
    with open(path, "wb") as buffer:
        shutil.copyfileobj(uploaded_file.file, buffer)

    db_file = DBFile(filename=uploaded_file.filename, path=path, project_id=project_id)
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    return db_file
