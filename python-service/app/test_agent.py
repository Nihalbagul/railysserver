"""
Simple test script for the AI agent.
Run this to test the agent functionality.
"""
import asyncio
import os
from dotenv import load_dotenv
from app.agent import AnalyticsAgent

load_dotenv()

async def test_agent():
    """Test the agent with sample questions."""
    agent = AnalyticsAgent()
    
    # Test questions
    test_questions = [
        "How much inventory should I reorder for next week?",
        "What were my top 5 selling products last week?",
        "Which products are likely to go out of stock in 7 days?",
    ]
    
    # Mock store_id and access_token for testing
    store_id = "test-store.myshopify.com"
    access_token = os.getenv('SHOPIFY_ACCESS_TOKEN', 'test_token')
    
    for question in test_questions:
        print(f"\n{'='*60}")
        print(f"Question: {question}")
        print(f"{'='*60}")
        
        try:
            result = await agent.process_question(
                question=question,
                store_id=store_id,
                access_token=access_token
            )
            
            print(f"Answer: {result['answer']}")
            print(f"Confidence: {result['confidence']}")
            print(f"Query Used: {result.get('query_used', 'N/A')}")
            
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    print("Testing AI Agent...")
    print("Note: This requires OpenAI API key and Shopify access token")
    asyncio.run(test_agent())

