from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. The URL (SQLite is just a local file, perfect for dev)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# 2. The Engine 
# (Note: check_same_thread=False is ONLY needed for SQLite)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. The Session Factory
# autocommit=False: We want to manually say "commit" to save
# autoflush=False: Don't send data to DB until we are ready
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. The Base (The parent of all models)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db # This "hands over" the connection to the route
    finally: db.close() # This "hangs up the phone" automatically

