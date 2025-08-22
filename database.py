# Import necessary libraries for database operations
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite database URL - This creates a file called 'family_contacts.db' in your project folder
# SQLite is a lightweight database that stores data in a single file - perfect for learning and small projects
SQLALCHEMY_DATABASE_URL = "sqlite:///./family_contacts.db"

# Create database engine - This is the connection to your database
# SQLAlchemy engine handles the connection pool and database operations
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,  # Database connection string
    connect_args={"check_same_thread": False}  # SQLite specific setting for multiple threads
)

# Create SessionLocal class - This creates database sessions
# A session is like a conversation with the database where you can perform operations
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class - This is used to create database models
# All your database tables will inherit from this Base class
Base = declarative_base()

# Dependency function to get database session
# This function is used by FastAPI to provide a database session to your endpoints
def get_db():
    """
    Get a database session.
    
    This function creates a new database session for each request.
    The session is automatically closed when the request is finished.
    """
    # Create a new database session
    db = SessionLocal()
    try:
        # Yield the session to the endpoint that needs it
        # This is a generator function that provides the session
        yield db
    finally:
        # Always close the session when done
        # This ensures database connections are properly managed
        db.close()