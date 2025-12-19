from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.agent import AnalyticsAgent
from app.shopify_client import ShopifyClient
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Shopify AI Analytics Service")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agent and Shopify client
agent = AnalyticsAgent()
shopify_client = ShopifyClient()


class QuestionRequest(BaseModel):
    store_id: str
    question: str
    access_token: str = None  # Optional, can be passed or stored per store


class QuestionResponse(BaseModel):
    answer: str
    confidence: str
    query_used: str = None
    raw_data: dict = None


@app.get("/")
def read_root():
    return {"message": "Shopify AI Analytics Service is running"}


@app.post("/analyze", response_model=QuestionResponse)
async def analyze_question(request: QuestionRequest):
    """
    Main endpoint that receives natural language questions,
    generates ShopifyQL queries, executes them, and returns insights.
    """
    try:
        # Get access token (in production, fetch from database)
        access_token = request.access_token or os.getenv('SHOPIFY_ACCESS_TOKEN')
        
        if not access_token:
            raise HTTPException(
                status_code=401,
                detail="Shopify access token is required"
            )

        # Use agent to process the question
        result = await agent.process_question(
            question=request.question,
            store_id=request.store_id,
            access_token=access_token
        )

        return QuestionResponse(
            answer=result['answer'],
            confidence=result['confidence'],
            query_used=result.get('query_used'),
            raw_data=result.get('raw_data')
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing question: {str(e)}"
        )


@app.get("/health")
def health_check():
    return {"status": "healthy"}

