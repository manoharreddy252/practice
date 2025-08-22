# Test script for the Family Contacts API
# This script demonstrates how to use the API programmatically

import requests
import json
import time

# API base URL - Change this if you're running on a different port
BASE_URL = "http://localhost:8000"

def test_api():
    """
    Test all the API endpoints to make sure they work correctly.
    
    This function will:
    1. Check if the API is running
    2. Create a new contact
    3. Get all contacts
    4. Get the specific contact
    5. Update the contact
    6. Search for contacts
    7. Delete the contact
    """
    
    print("🚀 Starting Family Contacts API Test...")
    print("=" * 50)
    
    # Test 1: Check if API is running
    print("\n1️⃣ Testing API health...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ API is running and healthy!")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ API health check failed: {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure it's running on http://localhost:8000")
        return
    
    # Test 2: Create a new contact
    print("\n2️⃣ Creating a new contact...")
    new_contact = {
        "first_name": "John",
        "last_name": "Doe",
        "phone": "123-456-7890",
        "email": "john.doe@example.com",
        "relationship": "Father",
        "address": "123 Main St, City, State 12345",
        "birthday": "01/15/1970",
        "notes": "Loves gardening and cooking"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/contacts/",
            json=new_contact,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            created_contact = response.json()
            contact_id = created_contact["id"]
            print("✅ Contact created successfully!")
            print(f"   Contact ID: {contact_id}")
            print(f"   Name: {created_contact['first_name']} {created_contact['last_name']}")
        else:
            print(f"❌ Failed to create contact: {response.status_code}")
            print(f"   Error: {response.text}")
            return
    except Exception as e:
        print(f"❌ Error creating contact: {e}")
        return
    
    # Test 3: Get all contacts
    print("\n3️⃣ Getting all contacts...")
    try:
        response = requests.get(f"{BASE_URL}/contacts/")
        if response.status_code == 200:
            contacts = response.json()
            print(f"✅ Found {len(contacts)} contact(s)")
            for contact in contacts:
                print(f"   - {contact['first_name']} {contact['last_name']} (ID: {contact['id']})")
        else:
            print(f"❌ Failed to get contacts: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting contacts: {e}")
    
    # Test 4: Get the specific contact
    print(f"\n4️⃣ Getting contact with ID {contact_id}...")
    try:
        response = requests.get(f"{BASE_URL}/contacts/{contact_id}")
        if response.status_code == 200:
            contact = response.json()
            print("✅ Contact retrieved successfully!")
            print(f"   Name: {contact['first_name']} {contact['last_name']}")
            print(f"   Phone: {contact['phone']}")
            print(f"   Email: {contact['email']}")
        else:
            print(f"❌ Failed to get contact: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting contact: {e}")
    
    # Test 5: Update the contact
    print(f"\n5️⃣ Updating contact with ID {contact_id}...")
    update_data = {
        "phone": "987-654-3210",
        "notes": "Updated notes - loves both gardening and cooking!"
    }
    
    try:
        response = requests.put(
            f"{BASE_URL}/contacts/{contact_id}",
            json=update_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            updated_contact = response.json()
            print("✅ Contact updated successfully!")
            print(f"   New phone: {updated_contact['phone']}")
            print(f"   New notes: {updated_contact['notes']}")
        else:
            print(f"❌ Failed to update contact: {response.status_code}")
    except Exception as e:
        print(f"❌ Error updating contact: {e}")
    
    # Test 6: Search for contacts
    print("\n6️⃣ Searching for contacts with 'John'...")
    try:
        response = requests.get(f"{BASE_URL}/contacts/search/John")
        if response.status_code == 200:
            search_results = response.json()
            print(f"✅ Search completed! Found {len(search_results)} contact(s)")
            for contact in search_results:
                print(f"   - {contact['first_name']} {contact['last_name']}")
        else:
            print(f"❌ Search failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error searching contacts: {e}")
    
    # Test 7: Delete the contact
    print(f"\n7️⃣ Deleting contact with ID {contact_id}...")
    try:
        response = requests.delete(f"{BASE_URL}/contacts/{contact_id}")
        if response.status_code == 200:
            print("✅ Contact deleted successfully!")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Failed to delete contact: {response.status_code}")
    except Exception as e:
        print(f"❌ Error deleting contact: {e}")
    
    # Test 8: Verify deletion
    print(f"\n8️⃣ Verifying contact deletion...")
    try:
        response = requests.get(f"{BASE_URL}/contacts/{contact_id}")
        if response.status_code == 404:
            print("✅ Contact deletion verified! (404 Not Found)")
        else:
            print(f"❌ Contact still exists: {response.status_code}")
    except Exception as e:
        print(f"❌ Error verifying deletion: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 API testing completed!")
    print("\n💡 Tips:")
    print("   - Check the interactive documentation at http://localhost:8000/docs")
    print("   - Try different data combinations")
    print("   - Test error cases (invalid data, non-existent IDs)")
    print("   - The database file 'family_contacts.db' stores all your data")

if __name__ == "__main__":
    # Check if requests library is available
    try:
        import requests
    except ImportError:
        print("❌ The 'requests' library is not installed.")
        print("   Install it with: pip install requests")
        exit(1)
    
    # Run the tests
    test_api()