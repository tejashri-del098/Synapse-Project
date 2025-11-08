# Synapse - AI-Powered Knowledge Management System

![Status](https://img.shields.io/badge/Status-Active-success)
![Backend](https://img.shields.io/badge/Backend-FastAPI-009688)
![Frontend](https://img.shields.io/badge/Frontend-React-61DAFB)
![License](https://img.shields.io/badge/License-MIT-blue)

> A modern, full-stack knowledge management application with AI-powered summarization, built with FastAPI and React.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [AI Integration](#ai-integration)
- [Configuration](#configuration)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**Synapse** is a full-stack knowledge management system that helps you capture, organize, and retrieve information efficiently. It uses artificial intelligence to automatically generate summaries of your content, making it easier to review and understand your knowledge base at a glance.

The application consists of:
- **Backend**: RESTful API built with FastAPI (Python)
- **Frontend**: Modern, responsive UI built with React and Tailwind CSS
- **AI Integration**: Supports OpenAI, Anthropic Claude, and HuggingFace for intelligent summarization

## Features

### Core Features

- **Add Knowledge Items**: Store articles, ideas, products, tutorials, and guides
- **AI-Powered Summaries**: Automatically generate concise summaries using AI
- **Email Notifications**: Automatic weekly reminders for items created 7 days ago
- **Image Uploads**: Attach images to your knowledge items
- **Weekly Analytics**: View statistics and insights for items created in the last 7 days
- **Category Organization**: Classify items by custom categories
- **Type Classification**: Organize by type (Article, Idea, Product, Tutorial, Guide)
- **Real-time Updates**: Instant UI refresh after adding or deleting items
- **Search & Filter**: (Future enhancement)

### Technical Features

- **RESTful API**: Clean, well-documented endpoints
- **CORS Support**: Seamless frontend-backend communication
- **Form Data & JSON**: Flexible data handling
- **In-Memory Storage**: Fast, simple data persistence (easily replaceable with database)
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Error Handling**: Comprehensive error messages and validation
- **Auto-Generated API Docs**: Interactive Swagger UI and ReDoc
- **Background Scheduler**: Automated daily checks for notifications
- **SMTP Email Support**: Compatible with Gmail, Outlook, and custom SMTP servers

## Architecture

```
┌─────────────────┐         HTTP/REST         ┌─────────────────┐
│                 │  ◄────────────────────►   │                 │
│  React Frontend │      (Port 5173)          │  FastAPI Backend│
│   (Vite Dev)    │                           │   (Port 8000)   │
│                 │                           │                 │
└─────────────────┘                           └─────────────────┘
        │                                              │
        │                                              │
        ▼                                              ▼
┌─────────────────┐                           ┌─────────────────┐
│  TailwindCSS    │                           │  AI Services    │
│  Axios          │                           │  - OpenAI       │
│  React Router   │                           │  - Anthropic    │
└─────────────────┘                           │  - HuggingFace  │
                                              └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  In-Memory DB   │
                                              │  (Dict Store)   │
                                              └─────────────────┘
```

## Technology Stack

### Backend

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.8+ | Programming language |
| FastAPI | Latest | Web framework for building APIs |
| Uvicorn | Latest | ASGI server |
| Pydantic | Latest | Data validation |
| Python-dotenv | Latest | Environment variable management |
| OpenAI | Latest | AI summarization (optional) |

### Frontend

| Technology | Version | Purpose |
|------------|---------|---------|
| React | 18.2.0 | UI library |
| Vite | 5.0.8 | Build tool and dev server |
| TailwindCSS | 3.3.6 | Utility-first CSS framework |
| Axios | 1.6.2 | HTTP client |
| PostCSS | 8.4.32 | CSS processing |

## Project Structure

```
SynapseProject/
├── backend/
│   ├── main.py                 # FastAPI application & API endpoints
│   ├── ai_client.py           # AI integration wrapper
│   ├── utils.py               # Utility functions (summary generation)
│   ├── email_service.py       # Email notification service
│   ├── scheduler.py           # Background scheduler for notifications
│   ├── test_api.py            # Backend API tests
│   ├── uploads/               # Uploaded images directory
│   ├── .env.example           # Environment variables template
│   ├── requirements.txt       # Python dependencies
│   ├── README.md              # Backend documentation
│   └── README_QUICKSTART.md   # Quick start guide
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── AddItemForm.jsx      # Form to add new items
│   │   │   ├── ItemCard.jsx         # Display individual item
│   │   │   ├── ItemDetailModal.jsx  # Modal for item details
│   │   │   ├── ItemsList.jsx        # List all items
│   │   │   └── WeeklyFeed.jsx       # Weekly summary display
│   │   ├── App.jsx            # Main application component
│   │   ├── main.jsx           # React entry point
│   │   └── index.css          # Global styles
│   ├── public/
│   │   └── test-connection.html  # API connection test page
│   ├── index.html             # HTML template
│   ├── vite.config.js         # Vite configuration
│   ├── tailwind.config.js     # Tailwind configuration
│   ├── postcss.config.js      # PostCSS configuration
│   └── package.json           # Frontend dependencies
│
├── test_app.py               # Comprehensive test suite
├── test_synapse.bat          # Windows batch test script
└── README.md                 # This file
```

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
- **Node.js 16+**: [Download Node.js](https://nodejs.org/)
- **npm or yarn**: Comes with Node.js
- **Git**: [Download Git](https://git-scm.com/) (optional)

## Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd SynapseProject
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Or install manually:
pip install fastapi uvicorn python-multipart python-dotenv APScheduler openai

# Configure environment variables for email notifications (optional)
# Copy the example file and edit it with your settings
cp .env.example .env
# Edit .env with your email and API key settings
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install

# Or using yarn
yarn install
```

## Running the Application

### Option 1: Run Services Separately

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```
Backend will start on: http://localhost:8000

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```
Frontend will start on: http://localhost:5173

### Option 2: Using Python Test Script

```bash
# Make sure both servers are running, then:
python test_app.py
```

### Option 3: Using Batch Script (Windows)

```bash
# Make sure both servers are running, then:
test_synapse.bat
```

## API Documentation

Once the backend is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Main Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check & API info |
| POST | `/add_item` | Create a new item (Form data) |
| GET | `/get_items` | Retrieve all items |
| GET | `/get_items/recent` | Get items from last 7 days |
| GET | `/get_item/{id}` | Get a specific item by ID |
| GET | `/weekly_summary` | Get weekly statistics |
| DELETE | `/delete_item/{id}` | Delete an item |
| GET | `/notifications/status` | Get email notification configuration status |
| POST | `/notifications/test` | Send a test email notification |
| POST | `/notifications/check` | Manually trigger notification check |

### Example API Calls

**Add a new item (using curl):**
```bash
curl -X POST http://localhost:8000/add_item \
  -F "title=My Article" \
  -F "content=This is the content of my article about AI." \
  -F "category=Technology" \
  -F "type=Article" \
  -F "image=@path/to/image.jpg"
```

**Get all items:**
```bash
curl http://localhost:8000/get_items
```

**Get weekly summary:**
```bash
curl http://localhost:8000/weekly_summary
```

## Testing

### Automated Test Suite

Run the comprehensive test suite to verify all features:

```bash
# Ensure both backend and frontend are running first

# Run Python test suite
python test_app.py
```

**Test Coverage:**
- ✓ Backend health check
- ✓ Frontend health check
- ✓ Add item functionality
- ✓ Get items functionality
- ✓ Weekly summary generation
- ✓ Delete item functionality

Expected output: **6/6 tests passed**

### Manual Testing

1. Open http://localhost:5173 in your browser
2. Use the API test page: http://localhost:5173/test-connection.html
3. Try adding an item through the UI
4. View weekly summary
5. Delete items

## AI Integration

Synapse supports multiple AI providers for intelligent summarization:

### OpenAI (Active)

**Setup:**
1. Get an API key from [OpenAI](https://platform.openai.com/)
2. Create a `.env` file in the `backend` directory:
   ```env
   OPENAI_API_KEY=sk-your-key-here
   ```
3. The app will automatically use OpenAI for summaries

**Models used:** GPT-3.5-turbo (fast and cost-effective)

### Anthropic Claude (Optional)

**Setup:**
1. Install: `pip install anthropic`
2. Add to `.env`: `ANTHROPIC_API_KEY=your-key-here`
3. Uncomment Claude integration in `backend/ai_client.py`

### HuggingFace (Optional)

**Setup:**
1. Get API key from [HuggingFace](https://huggingface.co/)
2. Add to `.env`: `HUGGINGFACE_API_KEY=your-key-here`
3. Uncomment HuggingFace integration in `backend/ai_client.py`

### Fallback Mode

If no AI provider is configured, the system automatically uses a fallback method that extracts the first 20 words of your content. This ensures the app works without any API keys.

## Email Notifications

Synapse automatically sends email reminders when items are exactly 7 days old, helping you review your knowledge at optimal intervals.

### Features

- **Automated Daily Checks**: Runs every day at 9:00 AM (customizable)
- **7-Day Reminders**: Sends emails for items created exactly one week ago
- **Beautiful HTML Emails**: Professional, responsive email templates
- **SMTP Support**: Works with Gmail, Outlook, and custom SMTP servers
- **Manual Testing**: Test endpoints to verify configuration

### Setup Instructions

#### 1. Configure Environment Variables

Edit the `.env` file in the `backend` directory:

```env
# Enable notifications
EMAIL_NOTIFICATIONS_ENABLED=true

# SMTP Configuration (Example for Gmail)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password-here
RECIPIENT_EMAIL=your-email@gmail.com
```

#### 2. Gmail Setup (Recommended)

For Gmail, you must use an **App Password**, not your regular password:

1. Enable 2-factor authentication on your Google account
2. Visit https://myaccount.google.com/apppasswords
3. Create a new app password for "Synapse"
4. Use that 16-character password in `SENDER_PASSWORD`

#### 3. Other Email Providers

**Outlook/Office 365:**
```env
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
```

**Custom SMTP Server:**
```env
SMTP_SERVER=your.smtp.server.com
SMTP_PORT=587  # or 465 for SSL
```

### Testing Email Configuration

After configuration, test your setup:

**1. Check Status:**
```bash
curl http://localhost:8000/notifications/status
```

**2. Send Test Email:**
```bash
curl -X POST http://localhost:8000/notifications/test
```

**3. Manual Check (for 7-day-old items):**
```bash
curl -X POST http://localhost:8000/notifications/check
```

### Customizing Notification Schedule

Edit `backend/scheduler.py` to customize when notifications are sent:

```python
# Default: Daily at 9:00 AM
self.scheduler.add_job(
    func=self.check_and_notify,
    trigger=CronTrigger(hour=9, minute=0),  # Change hour/minute
    id='daily_notification_check'
)
```

Common schedules:
- **Twice daily**: `hour=9, minute=0` and `hour=18, minute=0`
- **Every Monday**: `day_of_week='mon', hour=9, minute=0`
- **Hourly**: `trigger=CronTrigger(minute=0)` (for testing)

### Email Template Preview

The email notifications include:
- Attractive header with Synapse branding
- Item title, type, and category
- AI-generated summary
- Creation date
- Direct links to items (future enhancement)

### Troubleshooting

**Emails not sending:**
- Check `EMAIL_NOTIFICATIONS_ENABLED=true` in `.env`
- Verify SMTP credentials are correct
- For Gmail, ensure you're using an App Password
- Check server logs for error messages
- Test connection: `curl http://localhost:8000/notifications/status`

**Emails going to spam:**
- Add sender email to your contacts
- Check SPF/DKIM settings (for custom domains)
- Use a verified email address

## Configuration

### Environment Variables

Create a `.env` file in the `backend` directory:

```env
# AI Provider API Keys (Optional)
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
HUGGINGFACE_API_KEY=your-huggingface-key

# Server Configuration (Optional)
BACKEND_PORT=8000
FRONTEND_PORT=5173
```

### Backend Configuration

Edit `backend/main.py` to customize:
- CORS origins (line 65)
- Upload directory (line 77)
- Server host/port (line 425-429)

### Frontend Configuration

Edit `frontend/src/components/AddItemForm.jsx`:
- API URL (line 4): Change `http://localhost:8000` to your backend URL

## Screenshots

### Main Dashboard
The main interface showing the add item form, weekly feed, and items list.

### Weekly Summary
View analytics and statistics for knowledge items created in the last 7 days.

### Item Details
Click on any item to view full details including title, content, category, type, and AI-generated summary.

## Future Enhancements

- [ ] Database integration (PostgreSQL, MongoDB)
- [ ] User authentication & authorization
- [ ] Advanced search and filtering
- [ ] Tags and labels
- [ ] Export functionality (PDF, CSV)
- [ ] Markdown support
- [ ] Dark mode
- [ ] Mobile app
- [ ] Semantic search using embeddings
- [ ] Browser extension for quick capture

## Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check if port 8000 is available
- Verify all dependencies are installed: `pip install -r requirements.txt`

### Frontend won't start
- Ensure Node.js 16+ is installed
- Delete `node_modules` and `package-lock.json`, then run `npm install` again
- Check if port 5173 is available

### CORS errors
- Ensure backend is running before frontend
- Check CORS configuration in `backend/main.py` (line 63-69)

### AI summaries not working
- Verify your API key is correctly set in `.env`
- Check console for error messages
- The app will fallback to simple summarization if AI fails

### Tests failing
- Ensure both backend and frontend are running
- Check that ports 8000 and 5173 are accessible
- Verify there are no firewall blocks

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -m 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Open a Pull Request

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Contact & Support

For questions, issues, or suggestions:

- **Issues**: Open an issue on GitHub
- **Email**: your-email@example.com
- **Documentation**: See `/backend/README.md` and `/frontend/README.md`

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- UI powered by [React](https://react.dev/) and [Tailwind CSS](https://tailwindcss.com/)
- AI integration with [OpenAI](https://openai.com/)
- Created by Claude Code

---

**Made with ❤️ by Tejashree**

*Last Updated: November 2025*
