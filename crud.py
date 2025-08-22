# Import necessary libraries for database operations
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional

# Import our custom modules
from models import Contact
from schemas import ContactCreate, ContactUpdate

# CRUD = Create, Read, Update, Delete
# These are the basic operations you can perform on your database

def create_contact(db: Session, contact: ContactCreate) -> Contact:
    """
    Create a new contact in the database.
    
    This function takes the contact data and saves it to the database.
    
    Parameters:
    - db: Database session for performing operations
    - contact: Contact data to create
    
    Returns:
    - The created contact with all fields including ID and timestamps
    """
    # Create a new Contact object from the provided data
    db_contact = Contact(
        first_name=contact.first_name,
        last_name=contact.last_name,
        phone=contact.phone,
        email=contact.email,
        address=contact.address,
        relationship=contact.relationship,
        birthday=contact.birthday,
        notes=contact.notes
    )
    
    # Add the contact to the database session
    db.add(db_contact)
    
    # Commit the changes to the database
    # This actually saves the data to the database file
    db.commit()
    
    # Refresh the contact object to get the generated ID and timestamps
    db.refresh(db_contact)
    
    # Return the created contact
    return db_contact

def get_all_contacts(db: Session, skip: int = 0, limit: int = 100) -> List[Contact]:
    """
    Get all contacts from the database with optional pagination.
    
    This function retrieves contacts from the database, starting from 'skip' 
    and returning up to 'limit' contacts.
    
    Parameters:
    - db: Database session for performing operations
    - skip: Number of contacts to skip (for pagination)
    - limit: Maximum number of contacts to return
    
    Returns:
    - List of contacts
    """
    # Query the database for contacts
    # offset() skips the first 'skip' contacts
    # limit() returns maximum 'limit' contacts
    contacts = db.query(Contact).offset(skip).limit(limit).all()
    
    # Return the list of contacts
    return contacts

def get_contact_by_id(db: Session, contact_id: int) -> Optional[Contact]:
    """
    Get a specific contact by their ID.
    
    This function searches for a contact with the exact ID provided.
    
    Parameters:
    - db: Database session for performing operations
    - contact_id: The unique identifier of the contact
    
    Returns:
    - The contact if found, None if not found
    """
    # Query the database for a contact with the specific ID
    # first() returns the first (and should be only) result, or None if not found
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    
    # Return the contact or None
    return contact

def update_contact(db: Session, contact_id: int, contact_update: ContactUpdate) -> Optional[Contact]:
    """
    Update an existing contact in the database.
    
    This function finds a contact by ID and updates only the fields that are provided.
    
    Parameters:
    - db: Database session for performing operations
    - contact_id: The unique identifier of the contact to update
    - contact_update: The new contact data (only provided fields will be updated)
    
    Returns:
    - The updated contact if found and updated, None if not found
    """
    # First, get the existing contact from the database
    db_contact = get_contact_by_id(db, contact_id)
    
    # If contact not found, return None
    if db_contact is None:
        return None
    
    # Get all the fields from the update data
    update_data = contact_update.dict(exclude_unset=True)
    
    # Update only the fields that were provided
    for field, value in update_data.items():
        # setattr() sets the attribute of an object
        # This is equivalent to: db_contact.field = value
        setattr(db_contact, field, value)
    
    # Commit the changes to the database
    db.commit()
    
    # Refresh the contact object to get the updated timestamps
    db.refresh(db_contact)
    
    # Return the updated contact
    return db_contact

def delete_contact(db: Session, contact_id: int) -> bool:
    """
    Delete a contact from the database.
    
    This function finds a contact by ID and removes it from the database.
    
    Parameters:
    - db: Database session for performing operations
    - contact_id: The unique identifier of the contact to delete
    
    Returns:
    - True if contact was found and deleted, False if not found
    """
    # First, get the existing contact from the database
    db_contact = get_contact_by_id(db, contact_id)
    
    # If contact not found, return False
    if db_contact is None:
        return False
    
    # Delete the contact from the database
    db.delete(db_contact)
    
    # Commit the changes to the database
    db.commit()
    
    # Return True to indicate successful deletion
    return True

def search_contacts_by_name(db: Session, name: str) -> List[Contact]:
    """
    Search for contacts by name (partial match).
    
    This function searches for contacts whose first name or last name contains
    the search term (case-insensitive).
    
    Parameters:
    - db: Database session for performing operations
    - name: The name to search for
    
    Returns:
    - List of contacts that match the search criteria
    """
    # Query the database for contacts whose first or last name contains the search term
    # or_() means "first_name contains name OR last_name contains name"
    # ilike() performs case-insensitive pattern matching
    # %name% means "contains name anywhere in the field"
    contacts = db.query(Contact).filter(
        or_(
            Contact.first_name.ilike(f"%{name}%"),
            Contact.last_name.ilike(f"%{name}%")
        )
    ).all()
    
    # Return the list of matching contacts
    return contacts