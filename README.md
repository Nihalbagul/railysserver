# Shopify AI Analytics Application

An AI-powered analytics application that connects to Shopify stores, reads customer/order/inventory data, and allows users to ask natural-language questions. The system translates questions into ShopifyQL queries, fetches data from Shopify, and returns answers in simple, business-friendly language.

## Architecture

The application consists of two main components:

1. **Rails API (Backend Gateway)** - Handles authentication, request validation, and forwards questions to the Python service
2. **Python AI Service** - Uses LLM to understand questions, generate ShopifyQL queries, execute them, and provide insights

### System Flow

```
User Question → Rails API → Python AI Service → LLM Agent → Shopify API → Results → Business Explanation
```

## Project Structure

```
assessment/
├── rails-api/              # Ruby on Rails API application
│   ├── app/
│   │   └── controllers/
│   │       └── api/v1/
│   │           ├── questions_controller.rb
│   │           └── auth_controller.rb
│   ├── config/
│   └── Gemfile
│
└── python-service/         # Python FastAPI AI service
    ├── app/
    │   ├── main.py         # FastAPI application
    │   ├── agent.py        # AI agent with LLM integration
    │   ├── shopify_client.py  # Shopify API client
    │   └── query_builder.py   # Query builder fallback
    ├── requirements.txt
    └── run.py
```

## Setup Instructions

### Prerequisites

- Ruby 3.2.0+
- Rails 7.1+
- Python 3.9+
- PostgreSQL (optional, for production)
- OpenAI API key
- Shopify store credentials

### Step 1: Setup Rails API

1. Navigate to the Rails API directory:
```bash
cd rails-api
```

2. Install dependencies:
```bash
bundle install
```

3. Create and configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your Shopify credentials:
```
SHOPIFY_API_KEY=your_shopify_api_key
SHOPIFY_API_SECRET=your_shopify_api_secret
SHOPIFY_HOST=localhost:3000
PYTHON_SERVICE_URL=http://localhost:8000
```

4. Setup database (if using PostgreSQL):
```bash
rails db:create
rails db:migrate
```

5. Start the Rails server:
```bash
rails server
```

The API will be available at `http://localhost:3000`

### Step 2: Setup Python AI Service

1. Navigate to the Python service directory:
```bash
cd python-service
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create and configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
SHOPIFY_ACCESS_TOKEN=your_shopify_access_token_here
SHOPIFY_STORE_ID=your-store.myshopify.com
```

5. Start the Python service:
```bash
python run.py
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --port 8000
```

The service will be available at `http://localhost:8000`

## Agent Flow Description

The AI agent follows a 5-step workflow:

1. **Understand Intent**: Uses LLM to classify the question type (inventory, sales, customers), extract time periods, products, and metrics
2. **Plan Data Requirements**: Determines which Shopify tables, fields, and aggregations are needed
3. **Generate ShopifyQL**: Creates appropriate ShopifyQL queries or REST API endpoints
4. **Execute Query**: Calls Shopify API with the generated query
5. **Explain Results**: Converts raw technical data into simple, business-friendly explanations

## API Usage

### Authenticate with Shopify

First, authenticate your Shopify store:

```
GET /api/v1/auth/shopify?shop=your-store.myshopify.com
```

This will redirect to Shopify OAuth. After authentication, you'll receive an access token.

### Ask Questions

Send natural language questions to the API:

```bash
POST /api/v1/questions
Content-Type: application/json

{
  "store_id": "your-store.myshopify.com",
  "question": "How much inventory should I reorder for next week?"
}
```

### Example Questions

- "How many units of Product X will I need next month?"
- "Which products are likely to go out of stock in 7 days?"
- "What were my top 5 selling products last week?"
- "How much inventory should I reorder based on last 30 days sales?"
- "Which customers placed repeat orders in the last 90 days?"

### Sample Response

```json
{
  "answer": "Based on the last 30 days, you sell around 10 units per day. You should reorder at least 70 units to avoid stockouts next week.",
  "confidence": "medium",
  "query_used": "FROM orders SELECT sum(quantity) WHERE created_at > '2024-01-01'",
  "raw_data": {
    "data": {...}
  }
}
```

## Example API Requests

### Using cURL

```bash
# Ask a question
curl -X POST http://localhost:3000/api/v1/questions \
  -H "Content-Type: application/json" \
  -d '{
    "store_id": "example-store.myshopify.com",
    "question": "What were my top 5 selling products last week?"
  }'
```

### Using Python

```python
import requests

url = "http://localhost:3000/api/v1/questions"
payload = {
    "store_id": "example-store.myshopify.com",
    "question": "How much inventory should I reorder for next week?"
}

response = requests.post(url, json=payload)
print(response.json())
```

### Using JavaScript/Fetch

```javascript
fetch('http://localhost:3000/api/v1/questions', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    store_id: 'example-store.myshopify.com',
    question: 'Which products are likely to go out of stock in 7 days?'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

## Architecture Diagram

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │ HTTP POST /api/v1/questions
       ▼
┌─────────────────────────────────┐
│      Rails API (Port 3000)      │
│  - Authentication               │
│  - Request Validation           │
│  - Response Formatting          │
└──────┬──────────────────────────┘
       │ HTTP POST /analyze
       ▼
┌─────────────────────────────────┐
│  Python AI Service (Port 8000)  │
│  - LLM Agent                    │
│  - Query Generation             │
│  - Result Explanation           │
└──────┬──────────────────────────┘
       │ Shopify API Calls
       ▼
┌─────────────────────────────────┐
│      Shopify Store API          │
│  - Orders                       │
│  - Products                     │
│  - Inventory                    │
│  - Customers                    │
└─────────────────────────────────┘
```

## Features

- ✅ OAuth-based Shopify authentication
- ✅ Natural language question processing
- ✅ LLM-powered intent understanding
- ✅ ShopifyQL query generation
- ✅ REST API fallback for data fetching
- ✅ Business-friendly result explanations
- ✅ Error handling and validation
- ✅ CORS support for frontend integration

## Bonus Features (Optional)

The following features can be added:

- Caching Shopify responses
- Conversation memory for follow-up questions
- Query validation layer for ShopifyQL
- Metrics dashboard
- Retry & fallback logic in agent

## Error Handling

The application includes comprehensive error handling:

- **Validation Errors**: Missing required parameters
- **Authentication Errors**: Invalid Shopify tokens
- **Service Errors**: Python service unavailable
- **Shopify API Errors**: Invalid queries or API limits
- **LLM Errors**: Fallback to basic query generation

## Security Considerations

- Store Shopify access tokens securely (use database in production)
- Use environment variables for sensitive credentials
- Implement rate limiting for production
- Add request authentication/authorization
- Validate and sanitize all user inputs

## Testing

### Test Rails API

```bash
cd rails-api
rails test
```

### Test Python Service

```bash
cd python-service
pytest
```

## Troubleshooting

### Rails API Issues

- Ensure PostgreSQL is running (if using database)
- Check that all gems are installed: `bundle install`
- Verify environment variables are set correctly

### Python Service Issues

- Ensure virtual environment is activated
- Check OpenAI API key is valid
- Verify Python version is 3.9+

### Connection Issues

- Ensure both services are running
- Check that `PYTHON_SERVICE_URL` in Rails matches Python service URL
- Verify CORS settings if accessing from browser

## License

This project is created for assessment purposes.

## Author

Created as part of Shopify AI Analytics Assignment

