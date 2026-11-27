from pydantic import BaseModel, Field # Schema for creating, updating, and returning notes

class NoteCreate(BaseModel): # Schema for creating a new note
    title: str = Field(min_length=1, max_length=100) # Validate that the title is a string with a minimum length of 1 and a maximum length of 100

class NoteUpdate(BaseModel): # Schema for updating an existing note
    title: str = Field(min_length=1, max_length=100) # Validate that the title is a string with a minimum length of 1 and a maximum length of 100

class NoteResponse(BaseModel): # Schema for returning a note in the response
    id: int # The ID of the note
    title: str # The title of the note