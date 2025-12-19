# Project Structure

## Directory Layout

```
assessment/
├── README.md                    # Main documentation
├── SETUP.md                     # Quick setup guide
├── API_EXAMPLES.md              # API usage examples
├── PROJECT_STRUCTURE.md         # This file
│
├── rails-api/                   # Ruby on Rails API
│   ├── app/
│   │   ├── controllers/
│   │   │   ├── application_controller.rb
│   │   │   └── api/
│   │   │       └── v1/
│   │   │           ├── questions_controller.rb    # Main API endpoint
│   │   │           └── auth_controller.rb         # Shopify OAuth
│   │   └── models/              # (Optional: for storing tokens)
│   │
│   ├── config/
│   │   ├── application.rb       # Rails configuration
│   │   ├── routes.rb            # API routes
│   │   ├── database.yml         # Database config
│   │   ├── puma.rb              # Server config
│   │   ├── environments/
│   │   │   ├── development.rb
│   │   │   └── production.rb
│   │   └── initializers/
│   │       └── shopify_api.rb   # Shopify API setup
│   │
│   ├── Gemfile                  # Ruby dependencies
│   ├── .env.example            # Environment variables template
│   └── .gitignore
│
└── python-service/              # Python FastAPI AI Service
    ├── app/
    │   ├── __init__.py
    │   ├── main.py              # FastAPI application entry
    │   ├── agent.py             # AI agent with LLM integration
    │   ├── shopify_client.py    # Shopify API client
    │   ├── query_builder.py     # Query builder fallback
    │   └── test_agent.py        # Test script
    │
    ├── requirements.txt         # Python dependencies
    ├── run.py                   # Service runner
    ├── .env.example            # Environment variables template
    └── .gitignore
```

## Key Files Explained

### Rails API

- **`app/controllers/api/v1/questions_controller.rb`**: Main endpoint that receives questions and forwards to Python service
- **`app/controllers/api/v1/auth_controller.rb`**: Handles Shopify OAuth authentication flow
- **`config/routes.rb`**: Defines API routes
- **`config/initializers/shopify_api.rb`**: Configures Shopify API client

### Python Service

- **`app/main.py`**: FastAPI application with `/analyze` endpoint
- **`app/agent.py`**: Core AI agent that:
  - Understands user intent using LLM
  - Plans data requirements
  - Generates ShopifyQL queries
  - Executes queries
  - Explains results in business language
- **`app/shopify_client.py`**: Handles all Shopify API interactions
- **`app/query_builder.py`**: Fallback query builder when LLM fails

## Data Flow

1. **Client** → POST `/api/v1/questions` → **Rails API**
2. **Rails API** → Validates request → POST `/analyze` → **Python Service**
3. **Python Service** → **AI Agent** processes question:
   - Understands intent (LLM)
   - Plans data needs
   - Generates ShopifyQL (LLM)
   - Executes query → **Shopify API**
   - Explains results (LLM)
4. **Python Service** → Returns response → **Rails API** → **Client**

## Environment Variables

### Rails API (.env)
- `SHOPIFY_API_KEY`: Shopify app API key
- `SHOPIFY_API_SECRET`: Shopify app secret
- `SHOPIFY_HOST`: Host for OAuth redirects
- `PYTHON_SERVICE_URL`: URL of Python service (default: http://localhost:8000)

### Python Service (.env)
- `OPENAI_API_KEY`: OpenAI API key for LLM
- `SHOPIFY_ACCESS_TOKEN`: Default Shopify access token (optional)
- `SHOPIFY_STORE_ID`: Default store ID (optional)

## API Endpoints

### Rails API (Port 3000)
- `GET /api/v1/auth/shopify?shop=store.myshopify.com` - Initiate OAuth
- `GET /api/v1/auth/shopify/callback` - OAuth callback
- `POST /api/v1/questions` - Ask questions

### Python Service (Port 8000)
- `GET /` - Service info
- `GET /health` - Health check
- `POST /analyze` - Process question (called by Rails)

## Dependencies

### Rails
- `rails` - Web framework
- `shopify_api` - Shopify API client
- `httparty` - HTTP client for Python service
- `rack-cors` - CORS support
- `pg` - PostgreSQL adapter

### Python
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `openai` - OpenAI API client
- `httpx` - Async HTTP client
- `pydantic` - Data validation

