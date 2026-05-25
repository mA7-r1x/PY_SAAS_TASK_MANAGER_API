from app.database import engine, Base
from app.models import user  # This ensures the User model is "seen" by the creator
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas import UserCreate, UserOut, ProjectCreate, ProjectOut
from app.utils import hash_password
from fastapi.security import OAuth2PasswordRequestForm
from app.utils import verify_password
from app.oauth2 import create_access_token, get_current_user
from app.models import project
from app.models.project import Project
from typing import List
from app.schemas import TaskCreate, TaskOut
from app.models.project import Project
from app.models.task import Task

# 1. Create the database tables
# This looks at all classes inheriting from 'Base' and builds them in SQLite
Base.metadata.create_all(bind=engine)

# 2. Initialize the FastAPI app
app = FastAPI(title="SaaS Task Manager")

@app.get("/")
def read_root():
    return {"status": "Success", "message": "SaaS Backend is live"}

@app.post("/register", response_model=UserOut)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    # 1. The Check: Does the email exist?
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # 2. The Hash
    hashed_pwd = hash_password(user_data.password)

    # 3. The Save
    new_user = User(email=user_data.email, hashed_password=hashed_pwd)
    db.add(new_user)
    db.commit()
    db.refresh(new_user) # This grabs the ID the DB created

     # 4. The Return (Pydantic converts new_user to UserOut automatically)
    return new_user

@app.post("/login")
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 1. Look up the user by email (stored in the 'username' field of the form)
    user = db.query(User).filter(User.email == user_credentials.username).first()

    # 2. Check if user exists AND password is correct
    if not user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials"
    )
    if not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials"
    )

    # 3. Create the "Passport" (JWT Token)
    # We put the user's ID inside the token so we know who they are later
    access_token = create_access_token(data={"user_id": user.id})
    # 4. Return the token
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/projects", response_model=ProjectOut)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user) # The Bouncer
):
    # 1. Create the new project object
    # We unpack the title/description and manually add the owner_id from the token
    new_project = Project(
        **project_data.model_dump(),
        owner_id=current_user.id
    )

    # 2. Save to database
    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


@app.get("/projects", response_model=List[ProjectOut])
def get_my_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # 1. Query the database
    # 2. Filter so we ONLY get projects where owner_id matches the logged-in user
    projects = db.query(Project).filter(Project.owner_id == current_user.id).all()

    return projects

@app.post("/tasks", response_model=TaskOut)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # 1. SECURITY CHECK: Does this project belong to the logged-in user?
    project = db.query(Project).filter(
        Project.id == task_data.project_id,
        Project.owner_id == current_user.id
    ).first()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to add tasks to this project."
        )
    
    # 2. CREATE THE TASK
    new_task = Task(**task_data.model_dump())

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task