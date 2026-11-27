
from sqlalchemy import String, Integer, Text # Import String, Integer, and Text types from the sqlalchemy module
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column # Import DeclarativeBase, Mapped, and mapped_column from the sqlalchemy.orm module


# Create Base class
class Base(DeclarativeBase): # Create a base class for declarative class definitions
    pass # This class will be used as a base for all ORM models, allowing them to inherit common functionality and metadata.


# Create Note model
class Note(Base): # Create a Note model that inherits from the Base class 
    __tablename__ = "notes" # Define the name of the table in the database that this model will be mapped to

    id: Mapped[int] = mapped_column( # Define the id column
        Integer, # Define the data type of the id column as Integer
        primary_key=True, # Set the id column as the primary key of the table
        index=True # Create an index on the id column for faster lookups
    )

    title: Mapped[str] = mapped_column( # Define the title column
        String(100), # Define the data type of the title column as String with a maximum length of 100
        nullable=False # Set the title column as not nullable
    )
