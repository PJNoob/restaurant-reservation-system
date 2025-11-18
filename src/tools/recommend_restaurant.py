from typing import Dict, Any
from .base_tool import BaseTool
from src.database.db_manager import DatabaseManager

class RecommendRestaurantTool(BaseTool):
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def execute(self, **kwargs) -> Dict[str, Any]:
        """Provide personalized restaurant recommendations"""
        try:
            preferences = kwargs.get('preferences', '').lower()
            party_size = kwargs.get('party_size', 2)

            # Extract filters from preferences
            filters = {'min_capacity': party_size}

            # Map preferences to filters
            cuisine_keywords = {
                'italian': 'Italian', 'chinese': 'Chinese', 'japanese': 'Japanese',
                'mexican': 'Mexican', 'indian': 'Indian', 'thai': 'Thai',
                'french': 'French', 'american': 'American'
            }

            for keyword, cuisine in cuisine_keywords.items():
                if keyword in preferences:
                    filters['cuisine'] = cuisine
                    break

            # Price preferences
            if 'expensive' in preferences or 'fine dining' in preferences:
                filters['price_range'] = '$$$$'
            elif 'cheap' in preferences or 'budget' in preferences:
                filters['price_range'] = '$'
            elif 'moderate' in preferences:
                filters['price_range'] = '$$'

            # Search restaurants
            restaurants = self.db.search_restaurants(filters)

            # Score and rank restaurants
            scored_restaurants = []
            for r in restaurants:
                score = r['rating']

                # Boost for amenities matching preferences
                if 'romantic' in preferences and 'Private Dining' in r['amenities']:
                    score += 0.5
                if 'outdoor' in preferences and 'Outdoor Seating' in r['amenities']:
                    score += 0.5
                if 'vegan' in preferences and 'Vegan Options' in r['amenities']:
                    score += 0.5
                if 'bar' in preferences and 'Bar' in r['amenities']:
                    score += 0.3

                r['recommendation_score'] = score
                scored_restaurants.append(r)

            # Sort by score
            scored_restaurants.sort(key=lambda x: x['recommendation_score'], reverse=True)

            # Return top 5
            top_recommendations = scored_restaurants[:5]

            return {
                "success": True,
                "message": f"Found {len(top_recommendations)} recommendations based on your preferences",
                "data": top_recommendations
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error generating recommendations: {str(e)}",
                "data": []
            }

    def get_name(self) -> str:
        return "recommend_restaurant"

    def get_description(self) -> str:
        return "Get personalized restaurant recommendations"
