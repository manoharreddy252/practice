# Import necessary libraries for database models
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from database import Base

# Contact model - This defines the structure of your contacts table
# Each field in this class becomes a column in your database table
class Contact(Base):
    """
    Contact model representing a family member's contact information.
    
    This class defines the database table structure using SQLAlchemy.
    Each instance of this class represents one row in the contacts table.
    """
    
    # Table name in the database
    __tablename__ = "contacts"
    
    # Primary key - Unique identifier for each contact
    # Auto-increment means the database automatically assigns the next available number
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # Contact's first name - Required field, maximum 50 characters
    first_name = Column(String(50), nullable=False, index=True)
    
    # Contact's last name - Required field, maximum 50 characters
    last_name = Column(String(50), nullable=False, index=True)
    
    # Contact's phone number - Required field, maximum 20 characters
    phone = Column(String(20), nullable=False, index=True)
    
    # Contact's email address - Optional field, maximum 100 characters
    email = Column(String(100), nullable=True, index=True)
    
    # Contact's address - Optional field, can store longer text
    address = Column(Text, nullable=True)
    
    # Contact's relationship to you - Optional field, maximum 50 characters
    # Examples: "Mother", "Father", "Sister", "Brother", "Cousin", etc.
    relationship = Column(String(50), nullable=True)
    
    # Contact's birthday - Optional field, stored as text for simplicity
    # In a real application, you might use Date type
    birthday = Column(String(20), nullable=True)
    
    # Additional notes about the contact - Optional field
    notes = Column(Text, nullable=True)
    
    # Timestamp when the contact was created - Automatically set when record is created
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Timestamp when the contact was last updated - Automatically updated when record is modified
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        """
        String representation of the Contact object.
        This is useful for debugging and logging.
        """
        return f"<Contact(id={self.id}, name='{self.first_name} {self.last_name}', phone='{self.phone}')>"