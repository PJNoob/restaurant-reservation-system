from typing import Dict, Any
from .base_tool import BaseTool
from src.database.db_manager import DatabaseManager

class MakeReservationTool(BaseTool):
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def execute(self, **kwargs) -> Dict[str, Any]:
        """Create a new reservation"""
        try:
            # Validate required fields
            required = ['restaurant_id', 'customer_name', 'party_size',
                        'reservation_date', 'reservation_time']

            missing = [f for f in required if not kwargs.get(f)]
            if missing:
                return {
                    "success": False,
                    "message": f"Missing required fields: {', '.join(missing)}"
                }

            # Check availability first
            available = self.db.check_availability(
                kwargs['restaurant_id'],
                kwargs['reservation_date'],
                kwargs['reservation_time'],
                kwargs['party_size']
            )

            if not available:
                return {
                    "success": False,
                    "message": "Sorry, no availability for the requested time"
                }

            # Create reservation
            reservation_id = self.db.create_reservation(kwargs)

            if reservation_id:
                reservation = self.db.get_reservation(reservation_id)
                return {
                    "success": True,
                    "message": "Reservation created successfully!",
                    "data": reservation
                }
            else:
                return {
                    "success": False,
                    "message": "Failed to create reservation"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error creating reservation: {str(e)}"
            }

    def get_name(self) -> str:
        return "make_reservation"

    def get_description(self) -> str:
        return "Create a new restaurant reservation"
