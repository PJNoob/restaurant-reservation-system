from typing import Dict, Any
from .base_tool import BaseTool
from src.database.db_manager import DatabaseManager

class ModifyReservationTool(BaseTool):
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def execute(self, **kwargs) -> Dict[str, Any]:
        """Modify existing reservation"""
        try:
            reservation_id = kwargs.get('reservation_id')
            updates = kwargs.get('updates', {})

            if not reservation_id:
                return {
                    "success": False,
                    "message": "Reservation ID is required"
                }

            # Get current reservation
            reservation = self.db.get_reservation(reservation_id)
            if not reservation:
                return {
                    "success": False,
                    "message": "Reservation not found"
                }

            # If changing date/time/size, check availability
            if any(k in updates for k in ['reservation_date', 'reservation_time', 'party_size']):
                date = updates.get('reservation_date', reservation['reservation_date'])
                time = updates.get('reservation_time', reservation['reservation_time'])
                party_size = updates.get('party_size', reservation['party_size'])

                available = self.db.check_availability(
                    reservation['restaurant_id'], date, time, party_size
                )

                if not available:
                    return {
                        "success": False,
                        "message": "No availability for the requested changes"
                    }

            # Update reservation
            success = self.db.update_reservation(reservation_id, updates)

            if success:
                updated = self.db.get_reservation(reservation_id)
                return {
                    "success": True,
                    "message": "Reservation updated successfully!",
                    "data": updated
                }
            else:
                return {
                    "success": False,
                    "message": "Failed to update reservation"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error modifying reservation: {str(e)}"
            }

    def get_name(self) -> str:
        return "modify_reservation"

    def get_description(self) -> str:
        return "Modify an existing reservation"
