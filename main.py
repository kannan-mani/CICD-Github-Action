
from fastapi import FastAPI, Depends, HTTPException, status # Import FastAPI, Depends, HTTPException, and status from the fastapi module
from sqlalchemy.orm import Session # Import Session from the sqlalchemy.orm module

from database import get_db, engine # Import get_db and engine from the database module
from models import Base, Note # Import Base and Note from the models module
from schemas import NoteCreate, NoteUpdate, NoteResponse # Import NoteCreate, NoteUpdate, and NoteResponse from the schemas module


app = FastAPI() # Create a FastAPI instance

# Create database tables
Base.metadata.create_all(bind=engine) # Create all tables in the database using the metadata from the Base class and bind it to the engine


@app.get("/") # Define a GET endpoint for the root path
def home(): # Return a welcome message
    return {"message": "Welcome to the Notes API!"}


@app.get("/notes") # Define a GET endpoint for retrieving all notes
def read_notes(db: Session = Depends(get_db)): # Get a database session from the get_db dependency
    notes = db.query(Note).all() # Query all notes from the database
    return [{"id": note.id, "title": note.title} for note in notes] # Return a list of dictionaries containing the id and title of each note


@app.get("/notes/{note_id}") # Define a GET endpoint for retrieving a specific note by its ID
def read_note(note_id: int, db: Session = Depends(get_db)): # Get a database session from the get_db dependency

    note = db.get(Note, note_id) # Query the database for a note with the specified ID

    if note is None: # If the note is not found, raise a 404 HTTPException
        raise HTTPException( # Raise a 404 HTTPException if the note is not found
            status_code=404, # Set the status code to 404 (Not Found)
            detail="Note not found" # Set the detail message to "Note not found"
        )

    return {
        "id": note.id, # Return a dictionary containing the id and title of the note
        "title": note.title # Return the title of the note
    }


@app.post("/notes", status_code=status.HTTP_201_CREATED) # Define a POST endpoint for creating a new note
def create_note(note: NoteCreate, db: Session = Depends(get_db)): # Get a database session from the get_db dependency
    new_note = Note(title=note.title) # Create a new Note instance with the title from the request body
    db.add(new_note) # Add the new note to the database session
    db.commit() # Commit the transaction to save the new note to the database
    db.refresh(new_note) # Refresh the new note instance to get the updated data from the database
    return { 
        "id": new_note.id, # Return a dictionary containing the id and title of the new note
        "title": new_note.title # Return the title of the new note
    }


@app.put("/notes/{note_id}", response_model=NoteResponse) # Define a PUT endpoint for updating an existing note by its ID
def update_note(note_id: int, note: NoteUpdate, db: Session = Depends(get_db)): # Get a database session from the get_db dependency
    existing_note = db.get(Note, note_id) # Query the database for a note with the specified ID

    if existing_note is None: # If the note is not found, raise a 404 HTTPException
        raise HTTPException( # Raise a 404 HTTPException if the note is not found
            status_code=404, # Set the status code to 404 (Not Found)
            detail="Note not found" # Set the detail message to "Note not found"
        )

    existing_note.title = note.title # Update the title of the existing note with the new title from the request body
    db.commit() # Commit the transaction to save the updated note to the database
    db.refresh(existing_note) # Refresh the existing note instance to get the updated data from the database
    return existing_note # Return the updated note instance
 

@app.delete("/notes/{note_id}") # Define a DELETE endpoint for deleting an existing note by its ID
def delete_note(note_id: int, db: Session = Depends(get_db)): # Get a database session from the get_db dependency
    note = db.get(Note, note_id) # Query the database for a note with the specified ID

    if note is None: # If the note is not found, raise a 404 HTTPException
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note) # Delete the note from the database session
    db.commit() # Commit the transaction to save the changes to the database
    return "Note deleted successfully"