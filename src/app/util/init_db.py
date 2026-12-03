from src.app.core.database import Base, engine
from src.app.db.models.user import User

def create_tables():
    Base.metadata.create_all(bind=engine)