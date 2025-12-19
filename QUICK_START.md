# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Setup Rails API (Terminal 1)

```bash
cd rails-api
bundle install
cp .env.example .env
# Edit .env with your Shopify credentials
rails server
```

### Step 2: Setup Python Service (Terminal 2)

```bash
cd python-service
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your OpenAI API key
python run.py
```

### Step 3: Test It!

```bash
curl -X POST http://localhost:3000/api/v1/questions \
  -H "Content-Type: application/json" \
  -d '{
    "store_id": "your-store.myshopify.com",
    "question": "What were my top 5 selling products last week?"
  }'
```

## 📋 What You Need

- **Shopify Store**: A Shopify store (development store works)
- **Shopify App**: Create an app in your Shopify Partners dashboard
- **OpenAI API Key**: Get from https://platform.openai.com/api-keys
- **Ruby 3.2+**: `ruby --version`
- **Python 3.9+**: `python --version`

## 🔑 Getting Credentials

### Shopify App Setup

1. Go to https://partners.shopify.com
2. Create a new app
3. Get your API key and secret
4. Set redirect URL: `http://localhost:3000/api/v1/auth/shopify/callback`
5. Request scopes: `read_orders`, `read_products`, `read_inventory`, `read_customers`

### OpenAI API Key

1. Go to https://platform.openai.com
2. Sign up or log in
3. Navigate to API Keys
4. Create a new key
5. Copy and add to `.env` file

## ✅ Verification Checklist

- [ ] Rails server running on port 3000
- [ ] Python service running on port 8000
- [ ] Both `.env` files configured
- [ ] Can access http://localhost:3000
- [ ] Can access http://localhost:8000/health

## 🎯 Next Steps

1. Authenticate with Shopify: `GET /api/v1/auth/shopify?shop=your-store.myshopify.com`
2. Start asking questions using the examples in `API_EXAMPLES.md`
3. Review `README.md` for detailed documentation

## 🐛 Troubleshooting

**Rails won't start?**
- Check Ruby version: `ruby --version` (need 3.2+)
- Run `bundle install` again
- Check PostgreSQL is running (if using database)

**Python service won't start?**
- Check Python version: `python --version` (need 3.9+)
- Activate virtual environment
- Run `pip install -r requirements.txt` again

**Connection errors?**
- Ensure both services are running
- Check `PYTHON_SERVICE_URL` in Rails `.env` matches Python service URL
- Verify ports 3000 and 8000 are not in use

**OpenAI errors?**
- Verify API key is correct
- Check you have API credits
- Ensure key has proper permissions

## 📚 Documentation

- **README.md** - Full documentation
- **SETUP.md** - Detailed setup instructions
- **API_EXAMPLES.md** - API usage examples
- **PROJECT_STRUCTURE.md** - Code structure explanation

