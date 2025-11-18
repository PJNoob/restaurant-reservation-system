from typing import Dict, Any
from .base_tool import BaseTool
from src.database.db_manager import DatabaseManager

class SearchRestaurantsTool(BaseTool):
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def execute(self, **kwargs) -> Dict[str, Any]:
        """Search restaurants with filters"""
        try:
            filters = {k: v for k, v in kwargs.items() if v is not None}
            restaurants = self.db.search_restaurants(filters)

            if not restaurants:
                return {
                    "success": False,
                    "message": "No restaurants found matching your criteria",
                    "data": []
                }

            # Limit to top 10 results
            restaurants = restaurants[:10]

            return {
                "success": True,
                "message": f"Found {len(restaurants)} restaurants",
                "data": restaurants
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error searching restaurants: {str(e)}",
                "data": []
            }

    def get_name(self) -> str:
        return "search_restaurants"

    def get_description(self) -> str:
        return "Search for restaurants based on cuisine, location, price range, and capacity"
