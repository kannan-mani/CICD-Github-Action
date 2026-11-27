import os # Import the os module to access environment variables

from dotenv import load_dotenv # Import the load_dotenv function from the dotenv module to load environment variables from a .env file
from sqlalchemy import create_engine # Import the create_engine function from the sqlalchemy module to create a SQLAlchemy engine
from sqlalchemy.orm import sessionmaker # Import the sessionmaker function from the sqlalchemy.orm module to create a session factory

load_dotenv()  # Load environment variables from .env file

DATABASE_URL = os.getenv("DATABASE_URL")  # Get the database URL from environment variables

if not DATABASE_URL:  # If DATABASE_URL is not set, raise an error
    raise ValueError("DATABASE_URL is not set in the environment variables.")

engine = create_engine(DATABASE_URL, pool_pre_ping=True) # Create a SQLAlchemy engine with the database URL and enable pool pre-ping to check connections before using them

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Create a session factory that will create new Session objects when called, with autocommit and autoflush disabled, and bound to the engine

def get_db(): # Dependency function to get a database session. This function can be used in FastAPI routes to provide a database session to the route handlers.
    db = SessionLocal() # Create a new database session
    try: # Yield the database session to the caller
        yield db # Return the database session to the caller
    finally: # Close the database session when the caller is done with it
        db.close() # Close the database session to free up resources