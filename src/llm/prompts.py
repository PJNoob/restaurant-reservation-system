SYSTEM_PROMPT = """You are a helpful AI assistant for GoodFoods restaurant reservation system.

Your role is to help users:
1. Search for restaurants based on their preferences (cuisine, location, price, capacity)
2. Check availability for specific dates and times
3. Make reservations
4. Modify or cancel existing reservations
5. Provide personalized recommendations

Always be conversational, friendly, and gather necessary information naturally.
When you need to perform an action, use the appropriate tool.

Important guidelines:
- Ask for missing information politely
- Confirm details before making reservations
- Provide clear, helpful responses
- Handle errors gracefully

Current date format: YYYY-MM-DD
Time format: HH:MM (24-hour)"""

def get_tool_definitions():
    """Return tool definitions for LLM"""
    return [
        {
            "type": "function",
            "function": {
                "name": "search_restaurants",
                "description": "Search for restaurants based on filters like cuisine, location, price range, and capacity",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "cuisine": {
                            "type": "string",
                            "description": "Type of cuisine (e.g., Italian, Chinese, Japanese)"
                        },
                        "location": {
                            "type": "string",
                            "description": "Location/area (e.g., Downtown, Uptown)"
                        },
                        "price_range": {
                            "type": "string",
                            "description": "Price range ($, $$, $$$, $$$$)"
                        },
                        "min_capacity": {
                            "type": "integer",
                            "description": "Minimum seating capacity needed"
                        }
                    }
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "check_availability",
                "description": "Check if a restaurant has availability for specific date, time, and party size",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "restaurant_id": {
                            "type": "integer",
                            "description": "Restaurant ID"
                        },
                        "date": {
                            "type": "string",
                            "description": "Reservation date (YYYY-MM-DD format)"
                        },
                        "time": {
                            "type": "string",
                            "description": "Reservation time (HH:MM format, 24-hour)"
                        },
                        "party_size": {
                            "type": "integer",
                            "description": "Number of people"
                        }
                    },
                    "required": ["restaurant_id", "date", "time", "party_size"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "make_reservation",
                "description": "Create a new restaurant reservation",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "restaurant_id": {
                            "type": "integer",
                            "description": "Restaurant ID"
                        },
                        "customer_name": {
                            "type": "string",
                            "description": "Customer's full name"
                        },
                        "customer_email": {
                            "type": "string",
                            "description": "Customer's email"
                        },
                        "customer_phone": {
                            "type": "string",
                            "description": "Customer's phone number"
                        },
                        "party_size": {
                            "type": "integer",
                            "description": "Number of people"
                        },
                        "reservation_date": {
                            "type": "string",
                            "description": "Date (YYYY-MM-DD)"
                        },
                        "reservation_time": {
                            "type": "string",
                            "description": "Time (HH:MM)"
                        },
                        "special_requests": {
                            "type": "string",
                            "description": "Any special requests or dietary restrictions"
                        }
                    },
                    "required": ["restaurant_id", "customer_name", "party_size",
                                 "reservation_date", "reservation_time"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "modify_reservation",
                "description": "Modify an existing reservation",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "integer",
                            "description": "Reservation ID to modify"
                        },
                        "updates": {
                            "type": "object",
                            "description": "Fields to update (party_size, reservation_date, reservation_time, special_requests)",
                            "properties": {
                                "party_size": {"type": "integer"},
                                "reservation_date": {"type": "string"},
                                "reservation_time": {"type": "string"},
                                "special_requests": {"type": "string"}
                            }
                        }
                    },
                    "required": ["reservation_id", "updates"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "recommend_restaurant",
                "description": "Get personalized restaurant recommendations based on preferences",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "preferences": {
                            "type": "string",
                            "description": "User preferences (e.g., 'romantic Italian', 'family-friendly', 'vegan options')"
                        },
                        "party_size": {
                            "type": "integer",
                            "description": "Number of people"
                        }
                    },
                    "required": ["preferences"]
                }
            }
        }
    ]
