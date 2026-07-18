from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import List, Optional
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Session, SQLModel, select
from fastapi.middleware.cors import CORSMiddleware

from database import engine, get_session
from models import Task


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title="TODO API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"],
)

@app.post("/tasks/", response_model=Task)
def create_task(task: Task, session: Session = Depends(get_session)):
    task.id = None
    task.created_at = datetime.now(timezone.utc)
    
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@app.get("/tasks/", response_model=List[Task])
def get_tasks(
    status: Optional[str] = Query(None, description="all, done, undone"),
    sort_by: Optional[str] = Query(None, description="asc or desc by priority"),
    search: Optional[str] = Query(None, description="Search in title"),
    session: Session = Depends(get_session)
):
    query = select(Task)
    
    if status == "done":
        query = query.where(Task.is_completed == True)
    elif status == "undone":
        query = query.where(Task.is_completed == False)
        
    if search:
        query = query.where(Task.title.contains(search))
        
    if sort_by == "asc":
        query = query.order_by(Task.priority.asc())
    elif sort_by == "desc":
        query = query.order_by(Task.priority.desc())
        
    tasks = session.exec(query).all()
    return tasks


@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task_update: dict, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    for key, value in task_update.items():
        setattr(db_task, key, value)
        
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
        
    session.delete(db_task)
    session.commit()
    return {"message": "Task deleted successfully"}