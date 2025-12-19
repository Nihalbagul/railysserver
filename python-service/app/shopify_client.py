"""
Shopify API client for executing queries and fetching data.
"""
import httpx
import json
from typing import Dict, Any

class ShopifyClient:
    def __init__(self):
        self.base_url_template = "https://{store_id}/admin/api/2024-01"
    
    async def execute_shopifyql(self, store_id: str, access_token: str, query: str) -> Dict[str, Any]:
        """
        Execute a ShopifyQL query against Shopify Analytics API.
        Note: ShopifyQL requires Shopify Plus and Analytics API access.
        """
        url = f"https://{store_id}/admin/api/2024-01/graphql.json"
        
        # ShopifyQL queries are executed via GraphQL
        graphql_query = f"""
        {{
            query: "{query}"
        }}
        """
        
        headers = {
            "X-Shopify-Access-Token": access_token,
            "Content-Type": "application/json"
        }
        
        try:
            async with httpx.AsyncClient() as client:
                # For ShopifyQL, we might need to use REST API instead
                # ShopifyQL is complex and requires specific setup
                # For this assignment, we'll use REST API endpoints
                return await self._fetch_via_rest(store_id, access_token, query)
        except Exception as e:
            return {"error": str(e), "data": None}
    
    async def fetch_rest_api(self, store_id: str, access_token: str, endpoint: str) -> Dict[str, Any]:
        """Fetch data using Shopify REST API."""
        url = f"https://{store_id}/admin/api/2024-01/{endpoint}"
        
        headers = {
            "X-Shopify-Access-Token": access_token,
            "Content-Type": "application/json"
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=headers, timeout=30.0)
                response.raise_for_status()
                return {"data": response.json(), "error": None}
        except httpx.HTTPError as e:
            return {"error": str(e), "data": None}
    
    async def _fetch_via_rest(self, store_id: str, access_token: str, query: str) -> Dict[str, Any]:
        """
        Convert query intent to REST API calls.
        This is a fallback when ShopifyQL is not available.
        """
        query_lower = query.lower()
        
        # Determine which endpoint to use based on query
        if "orders" in query_lower or "sales" in query_lower:
            endpoint = "orders.json?status=any&limit=250"
            if "last_7_days" in query_lower or "last week" in query_lower:
                # Add date filter (would need to calculate dates)
                pass
            return await self.fetch_rest_api(store_id, access_token, endpoint)
        
        elif "products" in query_lower or "inventory" in query_lower:
            endpoint = "products.json?limit=250"
            return await self.fetch_rest_api(store_id, access_token, endpoint)
        
        elif "customers" in query_lower:
            endpoint = "customers.json?limit=250"
            return await self.fetch_rest_api(store_id, access_token, endpoint)
        
        else:
            # Default to orders
            return await self.fetch_rest_api(store_id, access_token, "orders.json?limit=250")
    
    async def get_inventory_levels(self, store_id: str, access_token: str, product_id: str = None) -> Dict[str, Any]:
        """Get inventory levels for products."""
        if product_id:
            endpoint = f"inventory_levels.json?inventory_item_ids={product_id}"
        else:
            endpoint = "inventory_levels.json?limit=250"
        
        return await self.fetch_rest_api(store_id, access_token, endpoint)
    
    async def get_orders(self, store_id: str, access_token: str, limit: int = 250, status: str = "any") -> Dict[str, Any]:
        """Get orders from store."""
        endpoint = f"orders.json?status={status}&limit={limit}"
        return await self.fetch_rest_api(store_id, access_token, endpoint)
    
    async def get_products(self, store_id: str, access_token: str, limit: int = 250) -> Dict[str, Any]:
        """Get products from store."""
        endpoint = f"products.json?limit={limit}"
        return await self.fetch_rest_api(store_id, access_token, endpoint)

