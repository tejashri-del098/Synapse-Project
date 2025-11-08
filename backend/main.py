"""
Synapse Backend - FastAPI application for managing knowledge items.

This application provides a RESTful API for managing knowledge items with:
- AI-powered summarization (OpenAI/Anthropic/HuggingFace)
- Weekly analytics and statistics
- Category and type-based organization
- In-memory storage (easily replaceable with database)

Author: Claude Code
Version: 1.0.0
"""

# ============================================================================
# IMPORTS
# ============================================================================

# FastAPI core - web framework and HTTP exception handling
from fastapi import FastAPI, HTTPException, File, UploadFile, Form
from fastapi.staticfiles import StaticFiles

# CORS middleware - enables frontend (React) to make cross-origin requests
from fastapi.middleware.cors import CORSMiddleware

# Pydantic - data validation and serialization using Python type hints
from pydantic import BaseModel

# Date/time handling for timestamp creation and filtering
from datetime import datetime, timedelta

# Type hints for better code documentation and IDE support
from typing import Dict, List, Optional

# UUID generation for unique item IDs
import uuid

# Logging for application events
import logging

# File system operations for image uploads
import os
import shutil

# Custom utility function for AI-powered summary generation
from utils import create_summary

# Email notification service and scheduler
from email_service import get_email_service
from scheduler import get_notification_scheduler


# ============================================================================
# APPLICATION INITIALIZATION
# ============================================================================

# Create FastAPI application instance with metadata
app = FastAPI(
    title="Synapse API",
    version="1.0.0",
    description="Knowledge management system with AI-powered summaries"
)

# ============================================================================
# MIDDLEWARE CONFIGURATION
# ============================================================================

# Configure Cross-Origin Resource Sharing (CORS)
# This allows the React frontend (running on port 5173) to communicate
# with this backend API (running on port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific frontend URL
    allow_credentials=True,  # Allow cookies and authentication headers
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, DELETE, etc.)
    allow_headers=["*"],  # Allow all headers
)

# ============================================================================
# STATIC FILE SERVING
# ============================================================================

# Mount uploads directory to serve uploaded images
# Create uploads directory if it doesn't exist
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Serve uploaded images at /uploads route
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")


# ============================================================================
# DATA STORAGE
# ============================================================================

# In-memory dictionary to store all items
# Key: item_id (UUID string)
# Value: item dictionary with all fields
# Note: In production, replace with a database (PostgreSQL, MongoDB, etc.)
items_store: Dict[str, dict] = {}


# ============================================================================
# NOTIFICATION SCHEDULER
# ============================================================================

# Initialize notification scheduler (will be started on app startup)
notification_scheduler = None


# ============================================================================
# DATA MODELS (Pydantic Schemas)
# ============================================================================
# These models define the structure of data for requests and responses
# Pydantic automatically validates data and generates OpenAPI documentation

class ItemCreate(BaseModel):
    """
    Schema for creating a new item (Request Body).

    Used when POSTing to /add_item endpoint.
    Does not include id, created_at, or summary as those are auto-generated.
    """
    title: str        # Item title (required)
    content: str      # Full text content (required)
    category: str     # Classification category (e.g., "Technology", "Business")
    type: str         # Item type (e.g., "Article", "Idea", "Product")


class ItemResponse(BaseModel):
    """
    Schema for item response (Response Body).

    Returned by all endpoints that provide item data.
    Includes all fields from ItemCreate plus auto-generated fields.
    """
    id: str                  # Unique identifier (UUID)
    title: str               # Item title
    content: str             # Full text content
    category: str            # Classification category
    type: str                # Item type
    created_at: str          # ISO format timestamp (e.g., "2025-11-08T14:56:22.019014")
    summary: str             # AI-generated or fallback summary
    image_url: Optional[str] # Optional URL to uploaded image (e.g., "/uploads/image.jpg")


class DeleteResponse(BaseModel):
    """
    Schema for delete operation response.

    Returned when deleting an item via DELETE /delete_item/{id}.
    """
    success: bool     # True if deletion succeeded
    message: str      # Human-readable confirmation message


class WeeklySummaryResponse(BaseModel):
    """
    Schema for weekly summary statistics.

    Returned by GET /weekly_summary endpoint.
    Provides aggregated data about items from the last 7 days.
    """
    total: int                  # Total number of items this week
    by_type: Dict[str, int]     # Count per type (e.g., {"Article": 5, "Idea": 3})
    examples: List[dict]        # Up to 5 sample items with basic info


# ============================================================================
# API ENDPOINTS
# ============================================================================

# ----------------------------------------------------------------------------
# Root Endpoint - Health Check
# ----------------------------------------------------------------------------

@app.get("/")
def read_root():
    """
    Root endpoint - API health check and information.

    Returns:
        dict: API name, version, and status

    Example:
        GET http://localhost:8000/
        Response: {"name": "Synapse API", "version": "1.0.0", "status": "running"}
    """
    return {
        "name": "Synapse API",
        "version": "1.0.0",
        "status": "running"
    }


# ----------------------------------------------------------------------------
# Create Item - POST Endpoint
# ----------------------------------------------------------------------------

@app.post("/add_item", response_model=ItemResponse)
async def add_item(
    title: str = Form(...),
    content: str = Form(...),
    category: str = Form(...),
    type: str = Form(...),
    image: Optional[UploadFile] = File(None)
):
    """
    Create a new item and store it in memory.

    Args:
        title (str): Item title
        content (str): Full text content
        category (str): Classification category
        type (str): Item type
        image (UploadFile, optional): Image file to attach to the item

    Returns:
        ItemResponse: The created item with generated id, timestamp, summary, and image URL
    """
    # Generate a unique ID for the item
    item_id = str(uuid.uuid4())

    # Create timestamp
    created_at = datetime.now().isoformat()

    # Generate summary from content
    summary = create_summary(content)

    # Handle image upload if provided
    image_url = None
    if image and image.filename:
        # Generate unique filename to avoid collisions
        file_extension = os.path.splitext(image.filename)[1]
        unique_filename = f"{item_id}{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        # Save the uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

        # Store the URL path (relative to server)
        image_url = f"/uploads/{unique_filename}"

    # Create the complete item
    new_item = {
        "id": item_id,
        "title": title,
        "content": content,
        "category": category,
        "type": type,
        "created_at": created_at,
        "summary": summary,
        "image_url": image_url
    }

    # Store the item
    items_store[item_id] = new_item

    return new_item


# ----------------------------------------------------------------------------
# Retrieve Items - GET Endpoints
# ----------------------------------------------------------------------------

@app.get("/get_items", response_model=List[ItemResponse])
def get_items():
    """
    Retrieve all items from storage.

    Returns:
        List[ItemResponse]: List of all stored items

    Example:
        GET http://localhost:8000/get_items
        Response: [{"id": "...", "title": "...", ...}, ...]
    """
    return list(items_store.values())


@app.get("/get_items/recent", response_model=List[ItemResponse])
def get_recent_items():
    """
    Retrieve items created in the last 7 days.

    Filters all items to return only those with a created_at timestamp
    within the past week.

    Returns:
        List[ItemResponse]: List of items created within the last 7 days

    Example:
        GET http://localhost:8000/get_items/recent
    """
    # Calculate the date 7 days ago from now
    seven_days_ago = datetime.now() - timedelta(days=7)

    # Filter items: keep only those created after seven_days_ago
    recent_items = [
        item for item in items_store.values()
        if datetime.fromisoformat(item["created_at"]) >= seven_days_ago
    ]

    return recent_items


# ----------------------------------------------------------------------------
# Weekly Summary - Analytics Endpoint
# ----------------------------------------------------------------------------

@app.get("/weekly_summary", response_model=WeeklySummaryResponse)
def get_weekly_summary():
    """
    Get a summary of items created in the last 7 days.

    Returns a JSON summary with:
    - total: Total number of items created this week
    - by_type: Count of items broken down by type
    - examples: List of sample items with id, title, and summary

    Returns:
        WeeklySummaryResponse: Weekly summary statistics
    """
    # Calculate the date 7 days ago
    seven_days_ago = datetime.now() - timedelta(days=7)

    # Filter items created in the last 7 days
    recent_items = [
        item for item in items_store.values()
        if datetime.fromisoformat(item["created_at"]) >= seven_days_ago
    ]

    # Calculate total
    total = len(recent_items)

    # Calculate breakdown by type
    by_type = {}
    for item in recent_items:
        item_type = item.get("type", "Unknown")
        by_type[item_type] = by_type.get(item_type, 0) + 1

    # Get example items (up to 5)
    examples = [
        {
            "id": item["id"],
            "title": item["title"],
            "summary": item["summary"],
            "type": item["type"],
            "category": item["category"]
        }
        for item in recent_items[:5]
    ]

    return {
        "total": total,
        "by_type": by_type,
        "examples": examples
    }


# ----------------------------------------------------------------------------
# Get Single Item - GET Endpoint with Path Parameter
# ----------------------------------------------------------------------------

@app.get("/get_item/{item_id}", response_model=ItemResponse)
def get_item(item_id: str):
    """
    Retrieve a specific item by its ID.

    Args:
        item_id (str): The unique identifier (UUID) of the item

    Returns:
        ItemResponse: The requested item with all fields

    Raises:
        HTTPException: 404 if item not found

    Example:
        GET http://localhost:8000/get_item/69838c78-9b4f-48fe-afce-c0dc48ef61e4
    """
    # Check if item exists in storage
    if item_id not in items_store:
        raise HTTPException(
            status_code=404,
            detail=f"Item with id '{item_id}' not found"
        )

    return items_store[item_id]


# ----------------------------------------------------------------------------
# Delete Item - DELETE Endpoint
# ----------------------------------------------------------------------------

@app.delete("/delete_item/{item_id}", response_model=DeleteResponse)
def delete_item(item_id: str):
    """
    Delete an item by its ID.

    Permanently removes the item from storage.

    Args:
        item_id (str): The unique identifier (UUID) of the item to delete

    Returns:
        DeleteResponse: Success status and confirmation message

    Raises:
        HTTPException: 404 if item not found

    Example:
        DELETE http://localhost:8000/delete_item/69838c78-9b4f-48fe-afce-c0dc48ef61e4
        Response: {"success": true, "message": "Item 'Title' deleted successfully"}
    """
    # Check if item exists before attempting to delete
    if item_id not in items_store:
        raise HTTPException(
            status_code=404,
            detail=f"Item with id '{item_id}' not found"
        )

    # Remove the item from storage and keep reference for response message
    deleted_item = items_store.pop(item_id)

    return {
        "success": True,
        "message": f"Item '{deleted_item['title']}' deleted successfully"
    }


# ----------------------------------------------------------------------------
# Notification Endpoints
# ----------------------------------------------------------------------------

@app.get("/notifications/status")
def get_notification_status():
    """
    Get the status of email notification system.

    Returns:
        dict: Configuration status and scheduler state
    """
    email_service = get_email_service()

    return {
        "enabled": email_service.enabled,
        "configured": email_service.is_configured(),
        "smtp_server": email_service.smtp_server if email_service.is_configured() else None,
        "sender_email": email_service.sender_email if email_service.is_configured() else None,
        "recipient_email": email_service.recipient_email if email_service.is_configured() else None,
        "scheduler_running": notification_scheduler.scheduler.running if notification_scheduler else False
    }


@app.post("/notifications/test")
def test_notification():
    """
    Send a test notification email.

    Returns:
        dict: Test result
    """
    email_service = get_email_service()

    if not email_service.is_configured():
        raise HTTPException(
            status_code=400,
            detail="Email service not configured. Please set SMTP environment variables."
        )

    # Test connection first
    if not email_service.test_connection():
        raise HTTPException(
            status_code=500,
            detail="Failed to connect to SMTP server. Check your credentials."
        )

    # Send test email with sample data
    from datetime import datetime, timedelta
    test_items = [
        {
            "id": "test-1",
            "title": "Test Notification Item",
            "content": "This is a test email notification from Synapse.",
            "summary": "Test notification to verify email service is working correctly.",
            "type": "Test",
            "category": "System",
            "created_at": (datetime.now() - timedelta(days=7)).isoformat()
        }
    ]

    success = email_service.send_weekly_reminder(test_items)

    if success:
        return {
            "success": True,
            "message": f"Test email sent to {email_service.recipient_email}"
        }
    else:
        raise HTTPException(
            status_code=500,
            detail="Failed to send test email. Check server logs for details."
        )


@app.post("/notifications/check")
def manual_notification_check():
    """
    Manually trigger a check for 7-day-old items and send notifications.

    Returns:
        dict: Check result with items found and email status
    """
    if notification_scheduler is None:
        raise HTTPException(
            status_code=400,
            detail="Notification scheduler not initialized"
        )

    result = notification_scheduler.manual_check()

    return {
        "success": True,
        "items_found": result["items_found"],
        "items": result["items"],
        "email_sent": result["email_sent"],
        "message": f"Found {result['items_found']} item(s) from 7 days ago"
    }


# ============================================================================
# APPLICATION LIFECYCLE EVENTS
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """
    Run tasks when the application starts.

    Initializes and starts the notification scheduler.
    """
    global notification_scheduler

    logger = logging.getLogger("uvicorn")
    logger.info("Starting Synapse API...")

    # Initialize notification scheduler
    try:
        notification_scheduler = get_notification_scheduler(items_store)
        notification_scheduler.start()
        logger.info("Notification scheduler initialized and started")
    except Exception as e:
        logger.warning(f"Failed to start notification scheduler: {e}")
        logger.warning("Email notifications will not be available")


@app.on_event("shutdown")
async def shutdown_event():
    """
    Run tasks when the application shuts down.

    Stops the notification scheduler gracefully.
    """
    global notification_scheduler

    logger = logging.getLogger("uvicorn")
    logger.info("Shutting down Synapse API...")

    # Stop notification scheduler
    if notification_scheduler:
        notification_scheduler.stop()
        logger.info("Notification scheduler stopped")


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

# This block runs only when the script is executed directly (not imported)
# It starts the Uvicorn ASGI server with the FastAPI application
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,              # FastAPI application instance
        host="0.0.0.0",   # Listen on all network interfaces
        port=8000         # Default port for Synapse backend
    )
