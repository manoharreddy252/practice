# Import necessary libraries and modules
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uvicorn

# Import our custom modules
from database import engine, get_db
from models import Base
from schemas import ContactCreate, ContactResponse, ContactUpdate
from crud import (
    create_contact,
    get_all_contacts,
    get_contact_by_id,
    update_contact,
    delete_contact,
    search_contacts_by_name
)

# Create database tables (this will create the tables if they don't exist)
Base.metadata.create_all(bind=engine)

# Create FastAPI application instance
# FastAPI is a modern web framework for building APIs with Python
app = FastAPI(
    title="Family Contacts API",  # API title that appears in documentation
    description="A simple REST API for managing family member contacts",  # API description
    version="1.0.0"  # API version
)

# Add CORS middleware to allow cross-origin requests
# CORS (Cross-Origin Resource Sharing) allows web pages to make requests to different domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (in production, specify exact domains)
    allow_credentials=True,  # Allow cookies and authentication headers
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Allow all headers
)

# Root endpoint - Welcome message
@app.get("/")
def read_root():
    """
    Root endpoint that returns a welcome message.
    This is the first endpoint users see when they visit your API.
    """
    return {"message": "Welcome to Family Contacts API! 🏠"}

# Health check endpoint - To check if API is running
@app.get("/health")
def health_check():
    """
    Health check endpoint to verify the API is running properly.
    Useful for monitoring and deployment checks.
    """
    return {"status": "healthy", "message": "API is running smoothly!"}

# Create a new contact endpoint
@app.post("/contacts/", response_model=ContactResponse)
def add_new_contact(
    contact: ContactCreate,  # This automatically validates the incoming data
    db: Session = Depends(get_db)  # Get database session from dependency
):
    """
    Create a new family contact.
    
    This endpoint accepts contact information and saves it to the database.
    The data is automatically validated using Pydantic models.
    """
    # Call the CRUD function to create the contact
    return create_contact(db=db, contact=contact)

# Get all contacts endpoint
@app.get("/contacts/", response_model=List[ContactResponse])
def get_contacts(
    skip: int = 0,  # Number of contacts to skip (for pagination)
    limit: int = 100,  # Maximum number of contacts to return
    db: Session = Depends(get_db)  # Get database session
):
    """
    Get all family contacts with optional pagination.
    
    Parameters:
    - skip: Number of contacts to skip (useful for pagination)
    - limit: Maximum number of contacts to return
    """
    # Call the CRUD function to get all contacts
    return get_all_contacts(db=db, skip=skip, limit=limit)

# Get a specific contact by ID endpoint
@app.get("/contacts/{contact_id}", response_model=ContactResponse)
def get_contact(
    contact_id: int,  # Contact ID from the URL path
    db: Session = Depends(get_db)  # Get database session
):
    """
    Get a specific family contact by their ID.
    
    Parameters:
    - contact_id: The unique identifier of the contact
    """
    # Call the CRUD function to get the contact
    contact = get_contact_by_id(db=db, contact_id=contact_id)
    
    # If contact not found, raise HTTP 404 error
    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")
    
    return contact

# Update a contact endpoint
@app.put("/contacts/{contact_id}", response_model=ContactResponse)
def update_existing_contact(
    contact_id: int,  # Contact ID from the URL path
    contact_update: ContactUpdate,  # Updated contact data
    db: Session = Depends(get_db)  # Get database session
):
    """
    Update an existing family contact.
    
    Parameters:
    - contact_id: The unique identifier of the contact to update
    - contact_update: The new contact information
    """
    # Call the CRUD function to update the contact
    updated_contact = update_contact(db=db, contact_id=contact_id, contact_update=contact_update)
    
    # If contact not found, raise HTTP 404 error
    if updated_contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")
    
    return updated_contact

# Delete a contact endpoint
@app.delete("/contacts/{contact_id}")
def delete_existing_contact(
    contact_id: int,  # Contact ID from the URL path
    db: Session = Depends(get_db)  # Get database session
):
    """
    Delete a family contact.
    
    Parameters:
    - contact_id: The unique identifier of the contact to delete
    """
    # Call the CRUD function to delete the contact
    success = delete_contact(db=db, contact_id=contact_id)
    
    # If contact not found, raise HTTP 404 error
    if not success:
        raise HTTPException(status_code=404, detail="Contact not found")
    
    return {"message": f"Contact with ID {contact_id} has been deleted successfully"}

# Search contacts by name endpoint
@app.get("/contacts/search/{name}", response_model=List[ContactResponse])
def search_contacts(
    name: str,  # Name to search for
    db: Session = Depends(get_db)  # Get database session
):
    """
    Search for family contacts by name.
    
    Parameters:
    - name: The name to search for (partial matches are supported)
    """
    # Call the CRUD function to search contacts
    return search_contacts_by_name(db=db, name=name)

# Main entry point - This runs when you execute this file directly
if __name__ == "__main__":
    # Run the FastAPI application using Uvicorn server
    # host="0.0.0.0" means the server will be accessible from any IP address
    # port=8000 is the port number where the API will run
    # reload=True enables auto-reload when you make changes to the code
    uvicorn.run(
        "main:app",  # Reference to our FastAPI app
        host="0.0.0.0",  # Server host
        port=8000,  # Server port
        reload=True  # Auto-reload on code changes
    )