from typing import Dict, Any
from .base_tool import BaseTool
from src.database.db_manager import DatabaseManager

class CheckAvailabilityTool(BaseTool):
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def execute(self, **kwargs) -> Dict[str, Any]:
        """Check restaurant availability"""
        try:
            restaurant_id = kwargs.get('restaurant_id')
            date = kwargs.get('date')
            time = kwargs.get('time')
            party_size = kwargs.get('party_size')

            if not all([restaurant_id, date, time, party_size]):
                return {
                    "success": False,
                    "available": False,
                    "message": "Missing required parameters"
                }

            available = self.db.check_availability(
                restaurant_id, date, time, party_size
            )

            return {
                "success": True,
                "available": available,
                "message": f"{'Available' if available else 'Not available'} for {party_size} people on {date} at {time}"
            }
        except Exception as e:
            return {
                "success": False,
                "available": False,
                "message": f"Error checking availability: {str(e)}"
            }

    def get_name(self) -> str:
        return "check_availability"

    def get_description(self) -> str:
        return "Check if a restaurant has availability for a specific date and time"
