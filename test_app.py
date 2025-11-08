"""
Synapse App - Quick Test Suite
Run this to verify all features are working
"""

import requests
import json
from datetime import datetime

print("="*60)
print("    SYNAPSE APP - QUICK TEST SUITE")
print("="*60)
print()

# Configuration
BACKEND_URL = "http://localhost:8000"
FRONTEND_URL = "http://localhost:5173"

def test_backend_health():
    """Test if backend is running"""
    print("[1/6] Testing Backend Health...")
    try:
        response = requests.get(f"{BACKEND_URL}/")
        if response.status_code == 200:
            print("✓ Backend is healthy:", response.json())
            return True
        else:
            print("✗ Backend returned status:", response.status_code)
            return False
    except Exception as e:
        print("✗ Backend is down:", e)
        return False

def test_frontend_health():
    """Test if frontend is running"""
    print("\n[2/6] Testing Frontend Health...")
    try:
        response = requests.get(FRONTEND_URL)
        if response.status_code == 200:
            print("✓ Frontend is running")
            return True
        else:
            print("✗ Frontend returned status:", response.status_code)
            return False
    except Exception as e:
        print("✗ Frontend is down:", e)
        return False

def test_add_item():
    """Test adding a new item"""
    print("\n[3/6] Testing Add Item...")
    item = {
        "title": "Test Item - " + datetime.now().strftime("%H:%M:%S"),
        "content": "This is a test item created by the automated test suite to verify the API is working correctly.",
        "category": "Testing",
        "type": "Article"
    }
    try:
        # Send as form data, not JSON (API expects Form data)
        response = requests.post(f"{BACKEND_URL}/add_item", data=item)
        if response.status_code == 200:
            data = response.json()
            print("✓ Item added successfully")
            print(f"  ID: {data['id']}")
            print(f"  Summary: {data['summary'][:50]}...")
            return data['id']
        else:
            print("✗ Failed to add item:", response.status_code)
            return None
    except Exception as e:
        print("✗ Error adding item:", e)
        return None

def test_get_items():
    """Test retrieving all items"""
    print("\n[4/6] Testing Get All Items...")
    try:
        response = requests.get(f"{BACKEND_URL}/get_items")
        if response.status_code == 200:
            items = response.json()
            print(f"✓ Retrieved {len(items)} items")
            if items:
                print(f"  Sample: {items[0]['title']}")
            return items
        else:
            print("✗ Failed to get items:", response.status_code)
            return []
    except Exception as e:
        print("✗ Error getting items:", e)
        return []

def test_weekly_summary():
    """Test weekly summary endpoint"""
    print("\n[5/6] Testing Weekly Summary...")
    try:
        response = requests.get(f"{BACKEND_URL}/weekly_summary")
        if response.status_code == 200:
            summary = response.json()
            print("✓ Weekly summary retrieved:")
            print(f"  Total items: {summary['total']}")
            print(f"  By type: {summary['by_type']}")
            return summary
        else:
            print("✗ Failed to get summary:", response.status_code)
            return None
    except Exception as e:
        print("✗ Error getting summary:", e)
        return None

def test_delete_item(item_id):
    """Test deleting an item"""
    print(f"\n[6/6] Testing Delete Item...")
    if not item_id:
        print("⊘ Skipping (no item to delete)")
        return False

    try:
        response = requests.delete(f"{BACKEND_URL}/delete_item/{item_id}")
        if response.status_code == 200:
            result = response.json()
            print("✓ Item deleted successfully")
            print(f"  Message: {result['message']}")
            return True
        else:
            print("✗ Failed to delete item:", response.status_code)
            return False
    except Exception as e:
        print("✗ Error deleting item:", e)
        return False

def main():
    """Run all tests"""
    results = []

    # Run tests
    results.append(("Backend Health", test_backend_health()))
    results.append(("Frontend Health", test_frontend_health()))

    item_id = test_add_item()
    results.append(("Add Item", item_id is not None))

    items = test_get_items()
    results.append(("Get Items", len(items) > 0))

    summary = test_weekly_summary()
    results.append(("Weekly Summary", summary is not None))

    results.append(("Delete Item", test_delete_item(item_id)))

    # Summary
    print("\n" + "="*60)
    print("    TEST RESULTS")
    print("="*60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} | {test_name}")

    print("-"*60)
    print(f"Result: {passed}/{total} tests passed")
    print("="*60)

    # Next steps
    print("\n📋 Next Steps:")
    print(f"  1. Open browser: {FRONTEND_URL}")
    print(f"  2. API Docs: {BACKEND_URL}/docs")
    print(f"  3. Test page: {FRONTEND_URL}/test-connection.html")
    print()

    return passed == total

if __name__ == "__main__":
    try:
        success = main()
        exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        exit(1)
