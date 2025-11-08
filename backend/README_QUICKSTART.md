# Synapse Backend - Quick Start Guide

Simple instructions to get the Synapse backend running.

## 📦 Prerequisites

- Python 3.7+ installed
- pip (Python package manager)

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Run the Server

```bash
python main.py
```

### Step 3: Verify It's Running

Open your browser to: **http://localhost:8000/docs**

You should see the interactive API documentation!

## ✅ That's It!

The backend is now running on:
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc

## 🧪 Test the API

### Option 1: Use the Browser

Open http://localhost:8000/docs and click "Try it out" on any endpoint.

### Option 2: Use curl

```bash
# Test health check
curl http://localhost:8000/

# Add an item
curl -X POST http://localhost:8000/add_item \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","content":"Testing the API","category":"Testing","type":"Article"}'

# Get all items
curl http://localhost:8000/get_items
```

## 🔧 Optional: Enable AI Summaries

By default, summaries use the first 20 words. To enable AI-powered summaries:

1. Get an API key from https://platform.openai.com/api-keys
2. Create `.env` file:
   ```bash
   cp .env.example .env
   ```
3. Edit `.env` and add your key:
   ```
   OPENAI_API_KEY=your-key-here
   USE_AI_SUMMARIES=true
   ```
4. Install OpenAI:
   ```bash
   pip install openai
   ```
5. Edit `ai_client.py` line 89-116 (uncomment the OpenAI code)
6. Restart the server

## 📁 Project Structure

```
backend/
├── main.py              # Main application (start here!)
├── utils.py             # Summary generation utilities
├── ai_client.py         # AI integration (optional)
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
└── README.md            # Full documentation
```

## 🛑 Stop the Server

Press **Ctrl+C** in the terminal where the server is running.

## 📖 Need More Help?

See **README.md** for:
- Full API documentation
- AI integration guide
- Troubleshooting
- Production deployment tips
