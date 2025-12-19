"""
Fallback query builder for generating basic ShopifyQL queries.
"""
from typing import Dict, Any

class QueryBuilder:
    def build_query(self, intent: Dict[str, Any], data_plan: Dict[str, Any]) -> str:
        """Build a basic ShopifyQL query based on intent and data plan."""
        
        question_type = intent.get("type", "other")
        time_period = intent.get("time_period", "last_30_days")
        
        if question_type == "inventory":
            return f"FROM products SELECT title, inventory_quantity WHERE inventory_quantity < 50"
        
        elif question_type == "sales":
            # Calculate date based on time period
            date_filter = self._get_date_filter(time_period)
            return f"FROM orders SELECT sum(total_price), count(*) WHERE created_at > '{date_filter}'"
        
        elif question_type == "customers":
            date_filter = self._get_date_filter(time_period)
            return f"FROM orders SELECT count(DISTINCT customer_id) WHERE created_at > '{date_filter}'"
        
        else:
            return "FROM orders SELECT * LIMIT 10"
    
    def _get_date_filter(self, time_period: str) -> str:
        """Convert time period to date filter."""
        from datetime import datetime, timedelta
        
        if time_period == "last_7_days":
            date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        elif time_period == "last_30_days":
            date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
        elif time_period == "last_90_days":
            date = (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
        else:
            date = "2024-01-01"
        
        return date

