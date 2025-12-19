# Quick Setup Guide

## Prerequisites Checklist

- [ ] Ruby 3.2.0+ installed
- [ ] Rails 7.1+ installed
- [ ] Python 3.9+ installed
- [ ] PostgreSQL installed (optional)
- [ ] OpenAI API key
- [ ] Shopify store credentials

## Step-by-Step Setup

### 1. Clone and Navigate

```bash
cd assessment
```

### 2. Setup Rails API

```bash
# Navigate to Rails directory
cd rails-api

# Install Ruby gems
bundle install

# Copy environment file
cp .env.example .env

# Edit .env with your credentials
# Add: SHOPIFY_API_KEY, SHOPIFY_API_SECRET, etc.

# Start Rails server (in one terminal)
rails server
```

### 3. Setup Python Service

```bash
# Open a new terminal, navigate to Python directory
cd python-service

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Mac/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install Python packages
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env with your OpenAI API key
# Add: OPENAI_API_KEY=your_key_here

# Start Python service (in this terminal)
python run.py
```

### 4. Test the Setup

```bash
# Test Python service health
curl http://localhost:8000/health

# Test Rails API (should return error without proper setup)
curl http://localhost:3000/api/v1/questions \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{"store_id": "test.myshopify.com", "question": "test"}'
```

## Common Issues

### Issue: Bundle install fails
**Solution**: Ensure Ruby version matches (3.2.0+). Use `rbenv` or `rvm` to manage Ruby versions.

### Issue: Python packages fail to install
**Solution**: Ensure Python 3.9+ is installed. Use `python3` instead of `python` if needed.

### Issue: Port already in use
**Solution**: Change ports in configuration files or stop the process using the port.

### Issue: OpenAI API errors
**Solution**: Verify your API key is correct and has sufficient credits.

### Issue: Shopify authentication fails
**Solution**: Ensure your Shopify app credentials are correct and the app has necessary permissions.

## Next Steps

1. Authenticate with Shopify using `/api/v1/auth/shopify`
2. Start asking questions using `/api/v1/questions`
3. Review the README.md for detailed API documentation

