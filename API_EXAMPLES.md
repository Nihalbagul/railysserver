# API Examples and Sample Requests

## Table of Contents

1. [Authentication](#authentication)
2. [Asking Questions](#asking-questions)
3. [Example Questions and Responses](#example-questions-and-responses)
4. [Error Responses](#error-responses)

## Authentication

### Step 1: Initiate OAuth Flow

```bash
GET http://localhost:3000/api/v1/auth/shopify?shop=your-store.myshopify.com
```

This redirects to Shopify's OAuth page. After authorization, you'll be redirected back with an access token.

### Step 2: Use Access Token

Store the access token securely. In production, this should be stored in a database.

## Asking Questions

### Basic Request

**Endpoint:** `POST /api/v1/questions`

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "store_id": "your-store.myshopify.com",
  "question": "How much inventory should I reorder for next week?"
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:3000/api/v1/questions \
  -H "Content-Type: application/json" \
  -d '{
    "store_id": "your-store.myshopify.com",
    "question": "How much inventory should I reorder for next week?"
  }'
```

**Python Example:**
```python
import requests

url = "http://localhost:3000/api/v1/questions"
payload = {
    "store_id": "your-store.myshopify.com",
    "question": "How much inventory should I reorder for next week?"
}

response = requests.post(url, json=payload)
data = response.json()
print(f"Answer: {data['answer']}")
print(f"Confidence: {data['confidence']}")
```

**JavaScript Example:**
```javascript
const response = await fetch('http://localhost:3000/api/v1/questions', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    store_id: 'your-store.myshopify.com',
    question: 'How much inventory should I reorder for next week?'
  })
});

const data = await response.json();
console.log('Answer:', data.answer);
console.log('Confidence:', data.confidence);
```

## Example Questions and Responses

### 1. Inventory Reorder Question

**Request:**
```json
{
  "store_id": "example-store.myshopify.com",
  "question": "How much inventory should I reorder for next week?"
}
```

**Response:**
```json
{
  "answer": "Based on the last 30 days, you sell around 10 units per day. You should reorder at least 70 units to avoid stockouts next week.",
  "confidence": "medium",
  "query_used": "FROM orders SELECT sum(quantity) WHERE created_at > '2024-01-01'",
  "raw_data": {
    "data": {
      "orders": [...]
    }
  }
}
```

### 2. Top Selling Products

**Request:**
```json
{
  "store_id": "example-store.myshopify.com",
  "question": "What were my top 5 selling products last week?"
}
```

**Response:**
```json
{
  "answer": "Your top 5 selling products last week were: Product A (45 units), Product B (32 units), Product C (28 units), Product D (21 units), and Product E (18 units).",
  "confidence": "high",
  "query_used": "FROM orders SELECT product_title, sum(quantity) WHERE created_at > '2024-01-15' GROUP BY product_title ORDER BY sum(quantity) DESC LIMIT 5",
  "raw_data": {
    "data": {
      "orders": [...]
    }
  }
}
```

### 3. Out of Stock Prediction

**Request:**
```json
{
  "store_id": "example-store.myshopify.com",
  "question": "Which products are likely to go out of stock in 7 days?"
}
```

**Response:**
```json
{
  "answer": "Based on current inventory levels and recent sales velocity, the following products are at risk of going out of stock in the next 7 days: Product X (currently 12 units, selling 3/day), Product Y (currently 8 units, selling 2/day).",
  "confidence": "medium",
  "query_used": "FROM products SELECT title, inventory_quantity WHERE inventory_quantity < 20",
  "raw_data": {
    "data": {
      "products": [...]
    }
  }
}
```

### 4. Customer Repeat Orders

**Request:**
```json
{
  "store_id": "example-store.myshopify.com",
  "question": "Which customers placed repeat orders in the last 90 days?"
}
```

**Response:**
```json
{
  "answer": "In the last 90 days, 45 customers placed repeat orders. The top repeat customers are: John Doe (5 orders), Jane Smith (4 orders), and Bob Johnson (3 orders).",
  "confidence": "high",
  "query_used": "FROM orders SELECT customer_id, count(*) WHERE created_at > '2024-01-01' GROUP BY customer_id HAVING count(*) > 1",
  "raw_data": {
    "data": {
      "orders": [...]
    }
  }
}
```

### 5. Sales Trends

**Request:**
```json
{
  "store_id": "example-store.myshopify.com",
  "question": "What were my sales trends over the last month?"
}
```

**Response:**
```json
{
  "answer": "Your sales over the last month show a positive trend. Week 1: $2,500, Week 2: $3,200, Week 3: $3,800, Week 4: $4,100. This represents a 64% growth over the month.",
  "confidence": "high",
  "query_used": "FROM orders SELECT sum(total_price), week(created_at) WHERE created_at > '2024-01-01' GROUP BY week(created_at)",
  "raw_data": {
    "data": {
      "orders": [...]
    }
  }
}
```

## Error Responses

### Missing Required Parameters

**Request:**
```json
{
  "store_id": "example-store.myshopify.com"
}
```

**Response (400 Bad Request):**
```json
{
  "error": "store_id and question are required"
}
```

### Invalid Store ID

**Response (500 Internal Server Error):**
```json
{
  "error": "AI service error",
  "details": "Invalid store ID or connection failed"
}
```

### Service Unavailable

**Response (503 Service Unavailable):**
```json
{
  "error": "Failed to connect to AI service",
  "details": "Connection timeout"
}
```

### Authentication Error

**Response (401 Unauthorized):**
```json
{
  "error": "Shopify access token is required"
}
```

## Testing with Postman

1. Create a new POST request
2. URL: `http://localhost:3000/api/v1/questions`
3. Headers: `Content-Type: application/json`
4. Body (raw JSON):
```json
{
  "store_id": "your-store.myshopify.com",
  "question": "Your question here"
}
```

## Testing with HTTPie

```bash
http POST http://localhost:3000/api/v1/questions \
  store_id="your-store.myshopify.com" \
  question="How much inventory should I reorder for next week?"
```

