from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    status = Column(String, default="Draft") # Draft, In Progress, Done
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 1. Link to the Project (The "Parent")
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)


    # 2. Link to a User (The "Assignee") - Optional
    assined_to = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    # 4. Relationships for easy access in Python
    project = relationship("Project", back_populates="tasks")
    assignee = relationship("User")
    