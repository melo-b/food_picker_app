from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. The Connection String (Telling SQLAlchemy where to find our Docker container)
DATABASE_URL = "postgresql://admin:password123@localhost:5432/restaurant_db"

# 2. The Engine & Session (The actual communication pipeline)
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. The Base Class
Base = declarative_base()

# 4. The ORM Model
class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    category = Column(String, nullable=False)

# 5. Initialization Function
def init_db():
    # This checks the engine and creates tables for any models we defined above
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables successfully created!")

if __name__ == "__main__":
    init_db()