from pydantic import BaseModel, EmailStr
from typing import Optional

# 1. The Shared Data (Everything common to a user)
class UserBase(BaseModel):
    email: EmailStr


# 2. The Data coming IN (Registration)
# It "inherits" email from UserBase and adds password
class UserCreate(UserBase):
    password: str

# 3. The Data going OUT (The response)
# It "inherits" email from UserBase and adds the database ID
class UserOut(UserBase):
    id: int

    # This is a special Pydantic config
    # It tells Pydantic: "It's okay if the data is a SQL object, not just a dict"
    class Config:
        from_attributes = True
        
class ProjectCreate(BaseModel):
    title: str
    description: str

class ProjectOut(ProjectCreate):
    id: int
    owner_id: int

    class Config:
        from_attributes = True


class TaskCreate(BaseModel):
    title: str
    projecT_id: int
    status:Optional[str] = "Draft"
    assigned_to: Optional[int] = None

class TaskOut(TaskCreate):
    id: int

    class Config:
        from_attributes = True