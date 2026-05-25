from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 1. The Foreign Key (The link to the User's ID)
    owner_ud = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    # 2. The Relationship (The "Magic" Python link)
    # This lets you do: my_project.owner to get the User object instantly
    owner = relationship("User")
    tasks = relationship("Task", back_populates="project")
    