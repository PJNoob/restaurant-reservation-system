import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional
import uuid

class DatabaseManager:
    def __init__(self, db_path="data/reservations.db", restaurants_path="data/restaurants.json"):
        self.db_path = db_path
        self.restaurants_path = restaurants_path
        self.restaurants = []
        self._init_db()
        self._load_restaurants()

    def _init_db(self):
        """Initialize database with schema"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS reservations (
                                                                   reservation_id TEXT PRIMARY KEY,
                                                                   restaurant_id TEXT NOT NULL,
                                                                   customer_name TEXT NOT NULL,
                                                                   customer_email TEXT NOT NULL,
                                                                   customer_phone TEXT NOT NULL,
                                                                   party_size INTEGER NOT NULL,
                                                                   reservation_date TEXT NOT NULL,
                                                                   reservation_time TEXT NOT NULL,
                                                                   status TEXT NOT NULL,
                                                                   special_requests TEXT,
                                                                   created_at TEXT NOT NULL,
                                                                   updated_at TEXT NOT NULL
                       )
                       """)

        cursor.execute("""
                       CREATE INDEX IF NOT EXISTS idx_restaurant_date
                           ON reservations(restaurant_id, reservation_date)
                       """)

        conn.commit()
        conn.close()

    def _load_restaurants(self):
        """Load restaurants from JSON"""
        try:
            with open(self.restaurants_path, 'r') as f:
                self.restaurants = json.load(f)
        except FileNotFoundError:
            self.restaurants = []

    def search_restaurants(self, cuisine=None, city=None, price_range=None,
                           features=None, min_rating=None) -> List[Dict]:
        """Search restaurants with filters"""
        results = self.restaurants.copy()

        if cuisine:
            results = [r for r in results if cuisine.lower() in
                       [c.lower() for c in r['cuisine_types']]]

        if city:
            results = [r for r in results if city.lower() in
                       r['location']['city'].lower()]

        if price_range:
            results = [r for r in results if r['price_range'] == price_range]

        if features:
            features_list = features if isinstance(features, list) else [features]
            results = [r for r in results if any(f in r['features'] for f in features_list)]

        if min_rating:
            results = [r for r in results if r['rating'] >= min_rating]

        return results

    def get_restaurant(self, restaurant_id: str) -> Optional[Dict]:
        """Get restaurant by ID"""
        for restaurant in self.restaurants:
            if restaurant['id'] == restaurant_id:
                return restaurant
        return None

    def check_availability(self, restaurant_id: str, date: str,
                           time: str, party_size: int) -> Dict:
        """Check if restaurant has availability"""
        restaurant = self.get_restaurant(restaurant_id)
        if not restaurant:
            return {"available": False, "reason": "Restaurant not found"}

        # Check capacity
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
                       SELECT SUM(party_size) FROM reservations
                       WHERE restaurant_id = ? AND reservation_date = ?
                         AND reservation_time = ? AND status = 'confirmed'
                       """, (restaurant_id, date, time))

        result = cursor.fetchone()
        conn.close()

        current_bookings = result[0] if result[0] else 0
        available_capacity = restaurant['capacity'] - current_bookings

        if available_capacity >= party_size:
            return {
                "available": True,
                "available_capacity": available_capacity,
                "restaurant_name": restaurant['name']
            }
        else:
            return {
                "available": False,
                "reason": "Insufficient capacity",
                "available_capacity": available_capacity
            }

    def create_reservation(self, restaurant_id: str, customer_name: str,
                           customer_email: str, customer_phone: str,
                           party_size: int, date: str, time: str,
                           special_requests: str = "") -> Dict:
        """Create a new reservation"""
        # Check availability first
        availability = self.check_availability(restaurant_id, date, time, party_size)
        if not availability['available']:
            return {"success": False, "error": availability['reason']}

        reservation_id = str(uuid.uuid4())
        now = datetime.now().isoformat()

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            cursor.execute("""
                           INSERT INTO reservations VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                           """, (reservation_id, restaurant_id, customer_name, customer_email,
                                 customer_phone, party_size, date, time, 'confirmed',
                                 special_requests, now, now))

            conn.commit()

            restaurant = self.get_restaurant(restaurant_id)

            return {
                "success": True,
                "reservation_id": reservation_id,
                "restaurant_name": restaurant['name'],
                "date": date,
                "time": time,
                "party_size": party_size
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            conn.close()

    def get_reservation(self, reservation_id: str) -> Optional[Dict]:
        """Get reservation by ID"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("""
                       SELECT * FROM reservations WHERE reservation_id = ?
                       """, (reservation_id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return dict(row)
        return None

    def update_reservation(self, reservation_id: str, **kwargs) -> Dict:
        """Update reservation"""
        reservation = self.get_reservation(reservation_id)
        if not reservation:
            return {"success": False, "error": "Reservation not found"}

        # Build update query
        allowed_fields = ['party_size', 'reservation_date', 'reservation_time',
                          'special_requests', 'status']
        updates = []
        values = []

        for key, value in kwargs.items():
            if key in allowed_fields:
                updates.append(f"{key} = ?")
                values.append(value)

        if not updates:
            return {"success": False, "error": "No valid fields to update"}

        values.append(datetime.now().isoformat())
        values.append(reservation_id)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            cursor.execute(f"""
                UPDATE reservations 
                SET {', '.join(updates)}, updated_at = ?
                WHERE reservation_id = ?
            """, values)

            conn.commit()
            return {"success": True, "reservation_id": reservation_id}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            conn.close()

    def cancel_reservation(self, reservation_id: str) -> Dict:
        """Cancel a reservation"""
        return self.update_reservation(reservation_id, status='cancelled')
