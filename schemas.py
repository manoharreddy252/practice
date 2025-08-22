# Import necessary libraries for data validation
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

# Base Contact schema - Common fields for all contact operations
class ContactBase(BaseModel):
    """
    Base schema for contact data validation.
    
    This class defines the common fields that all contact operations share.
    Pydantic automatically validates the data types and formats.
    """
    
    # Contact's first name - Required field, minimum 1 character, maximum 50 characters
    first_name: str = Field(..., min_length=1, max_length=50, description="Contact's first name")
    
    # Contact's last name - Required field, minimum 1 character, maximum 50 characters
    last_name: str = Field(..., min_length=1, max_length=50, description="Contact's last name")
    
    # Contact's phone number - Required field, minimum 10 characters, maximum 20 characters
    phone: str = Field(..., min_length=10, max_length=20, description="Contact's phone number")
    
    # Contact's email address - Optional field, must be valid email format if provided
    email: Optional[EmailStr] = Field(None, description="Contact's email address")
    
    # Contact's address - Optional field
    address: Optional[str] = Field(None, description="Contact's address")
    
    # Contact's relationship - Optional field, maximum 50 characters
    relationship: Optional[str] = Field(None, max_length=50, description="Contact's relationship to you")
    
    # Contact's birthday - Optional field, stored as string
    birthday: Optional[str] = Field(None, description="Contact's birthday (format: MM/DD/YYYY)")
    
    # Additional notes - Optional field
    notes: Optional[str] = Field(None, description="Additional notes about the contact")

# Schema for creating a new contact
class ContactCreate(ContactBase):
    """
    Schema for creating a new contact.
    
    This inherits all fields from ContactBase.
    When creating a contact, all required fields must be provided.
    """
    pass  # No additional fields needed for creation

# Schema for updating an existing contact
class ContactUpdate(BaseModel):
    """
    Schema for updating an existing contact.
    
    All fields are optional, so you can update only the fields you want to change.
    """
    
    # Optional fields that can be updated
    first_name: Optional[str] = Field(None, min_length=1, max_length=50, description="Contact's first name")
    last_name: Optional[str] = Field(None, min_length=1, max_length=50, description="Contact's last name")
    phone: Optional[str] = Field(None, min_length=10, max_length=20, description="Contact's phone number")
    email: Optional[EmailStr] = Field(None, description="Contact's email address")
    address: Optional[str] = Field(None, description="Contact's address")
    relationship: Optional[str] = Field(None, max_length=50, description="Contact's relationship to you")
    birthday: Optional[str] = Field(None, description="Contact's birthday (format: MM/DD/YYYY)")
    notes: Optional[str] = Field(None, description="Additional notes about the contact")

# Schema for contact responses (what the API returns)
class ContactResponse(ContactBase):
    """
    Schema for contact responses.
    
    This includes all the base fields plus the automatically generated fields
    like ID and timestamps.
    """
    
    # Contact's unique identifier
    id: int = Field(..., description="Unique identifier for the contact")
    
    # Timestamp when contact was created
    created_at: datetime = Field(..., description="When the contact was created")
    
    # Timestamp when contact was last updated
    updated_at: datetime = Field(..., description="When the contact was last updated")
    
    # Configure Pydantic to work with SQLAlchemy models
    class Config:
        # This allows Pydantic to work with SQLAlchemy models
        from_attributes = True
        
        # Example data for API documentation
        json_schema_extra = {
            "example": {
                "id": 1,
                "first_name": "John",
                "last_name": "Doe",
                "phone": "123-456-7890",
                "email": "john.doe@example.com",
                "address": "123 Main St, City, State 12345",
                "relationship": "Father",
                "birthday": "01/15/1970",
                "notes": "Loves gardening and cooking",
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }