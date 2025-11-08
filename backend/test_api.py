"""
Test script for Synapse API - demonstrates all endpoints
"""

import requests
import json
from datetime import datetime

# Base URL for the API
BASE_URL = "http://localhost:8000"

def print_response(title, response):
    """Pretty print API responses"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))

def main():
    print("\n*** Testing Synapse API ***\n")

    # Test 1: Check API is running
    print("\n[1] Testing GET / - API Root")
    response = requests.get(f"{BASE_URL}/")
    print_response("API Root", response)

    # Test 2: Add first item
    print("\n\n[2] Testing POST /add_item - Adding first item")
    item1 = {
        "title": "Machine Learning Basics",
        "content": "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It focuses on developing computer programs that can access data and use it to learn.",
        "category": "Education",
        "type": "Article"
    }
    response = requests.post(f"{BASE_URL}/add_item", json=item1)
    print_response("Add Item 1", response)
    item1_id = response.json()["id"]

    # Test 3: Add second item
    print("\n\n[3] Testing POST /add_item - Adding second item")
    item2 = {
        "title": "Python FastAPI Tutorial",
        "content": "FastAPI is a modern, fast web framework for building APIs with Python based on standard Python type hints. It's designed to be easy to use and learn while providing high performance.",
        "category": "Programming",
        "type": "Tutorial"
    }
    response = requests.post(f"{BASE_URL}/add_item", json=item2)
    print_response("Add Item 2", response)
    item2_id = response.json()["id"]

    # Test 4: Add third item
    print("\n\n[4] Testing POST /add_item - Adding third item")
    item3 = {
        "title": "React Hooks Guide",
        "content": "React Hooks are functions that let you use state and other React features without writing a class component. useState and useEffect are the most commonly used hooks.",
        "category": "Programming",
        "type": "Guide"
    }
    response = requests.post(f"{BASE_URL}/add_item", json=item3)
    print_response("Add Item 3", response)
    item3_id = response.json()["id"]

    # Test 5: Get all items
    print("\n\n[5] Testing GET /get_items - Retrieve all items")
    response = requests.get(f"{BASE_URL}/get_items")
    print_response("All Items", response)

    # Test 6: Get recent items (last 7 days)
    print("\n\n[6] Testing GET /get_items/recent - Recent items")
    response = requests.get(f"{BASE_URL}/get_items/recent")
    print_response("Recent Items (Last 7 Days)", response)

    # Test 7: Get specific item by ID
    print(f"\n\n[7] Testing GET /get_item/{{item_id}} - Get item by ID")
    response = requests.get(f"{BASE_URL}/get_item/{item1_id}")
    print_response(f"Get Item (ID: {item1_id})", response)

    # Test 8: Delete an item
    print(f"\n\n[8] Testing DELETE /delete_item/{{item_id}} - Delete item")
    response = requests.delete(f"{BASE_URL}/delete_item/{item2_id}")
    print_response(f"Delete Item (ID: {item2_id})", response)

    # Test 9: Verify deletion - Get all items again
    print("\n\n[9] Testing GET /get_items - Verify deletion")
    response = requests.get(f"{BASE_URL}/get_items")
    print_response("All Items After Deletion", response)

    # Test 10: Try to get deleted item (should fail)
    print(f"\n\n[10] Testing GET /get_item/{{item_id}} - Try to get deleted item (should return 404)")
    response = requests.get(f"{BASE_URL}/get_item/{item2_id}")
    print(f"\n{'='*60}")
    print(f"Get Deleted Item (Should Fail)")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))

    print("\n\n" + "="*60)
    print("SUCCESS: All tests completed!")
    print("="*60 + "\n")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\nERROR: Could not connect to the API.")
        print("Make sure the server is running on http://localhost:8000")
        print("\nTo start the server, run:")
        print("  cd backend")
        print("  python main.py")
    except Exception as e:
        print(f"\nERROR: {e}")
