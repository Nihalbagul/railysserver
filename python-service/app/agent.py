"""
AI Agent that processes natural language questions,
generates ShopifyQL queries, and provides business insights.
"""
import os
from openai import OpenAI
from app.shopify_client import ShopifyClient
from app.query_builder import QueryBuilder
import json

class AnalyticsAgent:
    def __init__(self):
        self.llm_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.shopify_client = ShopifyClient()
        self.query_builder = QueryBuilder()
        
    async def process_question(self, question: str, store_id: str, access_token: str):
        """
        Main agent workflow:
        1. Understand intent
        2. Plan data requirements
        3. Generate ShopifyQL
        4. Execute query
        5. Explain results
        """
        
        # Step 1: Understand intent and classify question
        intent = await self._understand_intent(question)
        
        # Step 2: Plan what data is needed
        data_plan = await self._plan_data_requirements(question, intent)
        
        # Step 3: Generate ShopifyQL query
        shopifyql_query = await self._generate_shopifyql(question, intent, data_plan)
        
        # Step 4: Execute query against Shopify
        raw_data = await self._execute_query(shopifyql_query, store_id, access_token)
        
        # Step 5: Convert results to business-friendly language
        answer, confidence = await self._explain_results(question, intent, raw_data)
        
        return {
            'answer': answer,
            'confidence': confidence,
            'query_used': shopifyql_query,
            'raw_data': raw_data
        }
    
    async def _understand_intent(self, question: str) -> dict:
        """Use LLM to understand user intent and classify the question."""
        
        prompt = f"""
        Analyze this Shopify analytics question and classify it:
        "{question}"
        
        Determine:
        1. Question type: inventory, sales, customers, or other
        2. Time period mentioned (if any)
        3. Specific products mentioned (if any)
        4. Metrics requested (units, revenue, count, etc.)
        
        Respond in JSON format:
        {{
            "type": "inventory|sales|customers|other",
            "time_period": "last_7_days|last_30_days|next_7_days|next_30_days|all_time",
            "products": ["product_name1", "product_name2"],
            "metrics": ["units", "revenue", "count"],
            "intent": "brief description"
        }}
        """
        
        try:
            response = self.llm_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a Shopify analytics expert. Analyze questions and return structured JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            intent_data = json.loads(response.choices[0].message.content)
            return intent_data
            
        except Exception as e:
            # Fallback to basic classification
            question_lower = question.lower()
            if 'inventory' in question_lower or 'stock' in question_lower or 'reorder' in question_lower:
                return {"type": "inventory", "time_period": "last_30_days", "products": [], "metrics": ["units"], "intent": "inventory management"}
            elif 'sales' in question_lower or 'selling' in question_lower or 'revenue' in question_lower:
                return {"type": "sales", "time_period": "last_30_days", "products": [], "metrics": ["revenue", "units"], "intent": "sales analysis"}
            elif 'customer' in question_lower or 'repeat' in question_lower:
                return {"type": "customers", "time_period": "last_90_days", "products": [], "metrics": ["count"], "intent": "customer analysis"}
            else:
                return {"type": "other", "time_period": "last_30_days", "products": [], "metrics": [], "intent": "general query"}
    
    async def _plan_data_requirements(self, question: str, intent: dict) -> dict:
        """Plan which Shopify data sources and fields are needed."""
        
        data_plan = {
            "tables": [],
            "fields": [],
            "filters": [],
            "aggregations": []
        }
        
        question_type = intent.get("type", "other")
        
        if question_type == "inventory":
            data_plan["tables"] = ["products", "inventory_levels", "orders"]
            data_plan["fields"] = ["quantity", "available", "product_title"]
            data_plan["aggregations"] = ["sum", "avg"]
            
        elif question_type == "sales":
            data_plan["tables"] = ["orders", "line_items"]
            data_plan["fields"] = ["total_price", "quantity", "product_title", "created_at"]
            data_plan["aggregations"] = ["sum", "count", "avg"]
            
        elif question_type == "customers":
            data_plan["tables"] = ["customers", "orders"]
            data_plan["fields"] = ["customer_id", "order_count", "created_at"]
            data_plan["aggregations"] = ["count", "distinct"]
            
        return data_plan
    
    async def _generate_shopifyql(self, question: str, intent: dict, data_plan: dict) -> str:
        """Generate ShopifyQL query using LLM."""
        
        prompt = f"""
        Generate a ShopifyQL query for this question: "{question}"
        
        Intent analysis:
        - Type: {intent.get('type')}
        - Time period: {intent.get('time_period')}
        - Products: {intent.get('products')}
        - Metrics: {intent.get('metrics')}
        
        Data plan:
        - Tables needed: {data_plan.get('tables')}
        - Fields needed: {data_plan.get('fields')}
        
        ShopifyQL syntax examples:
        - FROM orders SELECT sum(total_price) WHERE created_at > '2024-01-01'
        - FROM products SELECT title, inventory_quantity WHERE inventory_quantity < 10
        - FROM orders SELECT count(*) WHERE created_at > '2024-01-01' GROUP BY customer_id
        
        Generate ONLY the ShopifyQL query, nothing else. If ShopifyQL is not appropriate, 
        use REST API endpoints instead (return as "REST_API: endpoint_path").
        """
        
        try:
            response = self.llm_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a ShopifyQL expert. Generate valid ShopifyQL queries."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )
            
            query = response.choices[0].message.content.strip()
            # Clean up query (remove markdown code blocks if present)
            if query.startswith("```"):
                query = query.split("```")[1]
                if query.startswith("sql") or query.startswith("shopifyql"):
                    query = query.split("\n", 1)[1]
                query = query.strip()
            
            return query
            
        except Exception as e:
            # Fallback to basic query builder
            return self.query_builder.build_query(intent, data_plan)
    
    async def _execute_query(self, query: str, store_id: str, access_token: str) -> dict:
        """Execute the generated query against Shopify."""
        
        # Check if it's a REST API call or ShopifyQL
        if query.startswith("REST_API:"):
            endpoint = query.replace("REST_API:", "").strip()
            return await self.shopify_client.fetch_rest_api(store_id, access_token, endpoint)
        else:
            # Execute ShopifyQL query
            return await self.shopify_client.execute_shopifyql(store_id, access_token, query)
    
    async def _explain_results(self, question: str, intent: dict, raw_data: dict) -> tuple:
        """Convert raw data into business-friendly explanations."""
        
        prompt = f"""
        Original question: "{question}"
        
        Question type: {intent.get('type')}
        Raw data from Shopify: {json.dumps(raw_data, indent=2)}
        
        Convert this technical data into a simple, business-friendly answer.
        Be specific with numbers and timeframes. Use plain language.
        
        Respond with a JSON object:
        {{
            "answer": "clear business explanation in 2-3 sentences",
            "confidence": "high|medium|low"
        }}
        """
        
        try:
            response = self.llm_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a business analyst. Explain data insights in simple, actionable language."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return result.get("answer", "Unable to process the data."), result.get("confidence", "medium")
            
        except Exception as e:
            # Fallback explanation
            return self._generate_fallback_explanation(raw_data, intent), "low"
    
    def _generate_fallback_explanation(self, raw_data: dict, intent: dict) -> str:
        """Generate a basic explanation if LLM fails."""
        
        if not raw_data or not raw_data.get('data'):
            return "I couldn't retrieve the requested data. Please check your store connection and try again."
        
        data = raw_data.get('data', {})
        question_type = intent.get('type', 'other')
        
        if question_type == "inventory":
            return f"Based on the data retrieved, here are the inventory levels for your products."
        elif question_type == "sales":
            return f"Sales data has been retrieved. Please review the detailed results."
        else:
            return f"Data has been successfully retrieved from your Shopify store."

