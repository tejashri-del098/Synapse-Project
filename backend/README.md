# Synapse Backend

FastAPI backend for the Synapse knowledge management system with AI-powered summaries.

## Features

- RESTful API for managing knowledge items
- In-memory storage (dictionary-based)
- AI-powered summarization (OpenAI, Anthropic, Hugging Face)
- Automatic fallback to simple summaries
- CORS enabled for frontend integration
- Auto-generated API documentation

## Quick Start

### Installation

```bash
cd backend
pip install -r requirements.txt
```

### Running the Server

```bash
python main.py
```

The API will be available at:
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/add_item` | Create a new item with auto-generated summary |
| GET | `/get_items` | Retrieve all items |
| GET | `/get_items/recent` | Get items from last 7 days |
| GET | `/get_item/{id}` | Get a specific item by ID |
| DELETE | `/delete_item/{id}` | Delete an item |

## AI-Powered Summaries

The backend supports multiple AI providers for generating intelligent summaries.

### Setup AI Integration

#### Step 1: Choose Your Provider

We support three AI providers:

1. **OpenAI** (GPT-3.5, GPT-4)
   - Best for: High-quality summaries
   - Cost: Pay per token
   - Sign up: https://platform.openai.com/

2. **Anthropic** (Claude)
   - Best for: Accurate, nuanced summaries
   - Cost: Pay per token
   - Sign up: https://console.anthropic.com/

3. **Hugging Face** (Open-source models)
   - Best for: Free tier available
   - Cost: Free tier + paid options
   - Sign up: https://huggingface.co/

#### Step 2: Install Dependencies

Uncomment the relevant line in `requirements.txt` and install:

**For OpenAI:**
```bash
pip install openai==1.54.5
```

**For Anthropic:**
```bash
pip install anthropic==0.39.0
```

**For Hugging Face:**
```bash
pip install transformers==4.46.3 torch==2.5.1
```

#### Step 3: Configure Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API key:

**For OpenAI:**
```env
OPENAI_API_KEY=sk-proj-your-key-here
AI_PROVIDER=openai
USE_AI_SUMMARIES=true
```

**For Anthropic:**
```env
ANTHROPIC_API_KEY=sk-ant-your-key-here
AI_PROVIDER=anthropic
USE_AI_SUMMARIES=true
```

**For Hugging Face:**
```env
HUGGINGFACE_API_KEY=hf_your-token-here
AI_PROVIDER=huggingface
USE_AI_SUMMARIES=true
```

#### Step 4: Enable AI in Code

Edit `backend/ai_client.py` and uncomment the integration code for your chosen provider.

For example, for **OpenAI**, find this section and uncomment:

```python
# ==================== OPENAI INTEGRATION ====================
if self.provider == "openai" and self.api_key:
    try:
        from openai import OpenAI
        client = OpenAI(api_key=self.api_key)

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[...],
            max_tokens=50,
            temperature=0.5
        )

        summary = response.choices[0].message.content.strip()
        return summary[:max_length]
    except Exception as e:
        print(f"OpenAI API error: {e}")
        return self._fallback_summary(content)
```

#### Step 5: Restart the Server

```bash
python main.py
```

## How It Works

### Summary Generation Flow

1. **User creates an item** via POST `/add_item`
2. **Backend calls `create_summary()`** in `utils.py`
3. **AI Client is invoked** (`ai_client.py`)
   - If AI is enabled and API key is valid → AI-generated summary
   - If AI fails or is disabled → Fallback to first 20 words
4. **Summary is stored** with the item
5. **Item is returned** to the user with the summary

### Example Summary Generation

```python
from ai_client import generate_summary

content = """
Machine learning is a subset of artificial intelligence...
"""

# Generate AI-powered summary
summary = generate_summary(content)
print(summary)
# Output: "Machine learning enables systems to learn from data without explicit programming."
```

## Testing

### Test Basic API

```bash
cd backend
python test_api.py
```

### Test AI Client

```bash
cd backend
python ai_client.py
```

## Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | None |
| `ANTHROPIC_API_KEY` | Anthropic API key | None |
| `HUGGINGFACE_API_KEY` | Hugging Face token | None |
| `AI_PROVIDER` | Provider to use (openai/anthropic/huggingface) | openai |
| `USE_AI_SUMMARIES` | Enable AI summaries | false |

### Fallback Behavior

If AI is unavailable or fails:
- ✓ System automatically falls back to word-based summaries
- ✓ No errors shown to the user
- ✓ Application continues to work normally

## Project Structure

```
backend/
├── main.py              # FastAPI application
├── utils.py             # Utility functions (summary wrapper)
├── ai_client.py         # AI integration layer
├── requirements.txt     # Python dependencies
├── .env.example         # Environment template
├── test_api.py          # API test script
└── README.md            # This file
```

## Troubleshooting

### "No module named 'openai'"

Install the AI provider dependencies:
```bash
pip install openai
```

### "API key not found"

Make sure you've:
1. Created a `.env` file (copy from `.env.example`)
2. Added your API key to `.env`
3. Restarted the server

### Summaries are still word-based

Check that:
1. `USE_AI_SUMMARIES=true` in `.env`
2. AI provider code is uncommented in `ai_client.py`
3. API key is valid and has credits

### CORS errors from frontend

CORS is already enabled for all origins. If issues persist:
- Check that backend is running on port 8000
- Verify frontend is making requests to correct URL

## API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Both provide interactive API documentation and testing.

## Security Notes

- Never commit `.env` file to git
- Keep API keys secret
- Use environment variables in production
- Consider rate limiting for production use

## Future Enhancements

- [ ] Database integration (PostgreSQL, MongoDB)
- [ ] Vector embeddings for semantic search
- [ ] User authentication
- [ ] Batch summarization
- [ ] Custom summary length configuration
- [ ] Multiple language support

## License

MIT
