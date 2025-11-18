import json
import random
from datetime import datetime, timedelta
import uuid

def generate_restaurants(num_restaurants=75):
    """Generate synthetic restaurant data"""

    cuisines = ["Italian", "Chinese", "Indian", "Mexican", "Japanese",
                "Thai", "French", "American", "Mediterranean", "Korean"]

    cities = ["Downtown", "Midtown", "Uptown", "Westside", "Eastside"]

    features_pool = ["outdoor_seating", "wheelchair_accessible", "parking",
                     "wifi", "live_music", "private_dining", "bar", "takeout"]

    ambiance_pool = ["romantic", "family_friendly", "casual", "upscale",
                     "trendy", "quiet", "lively"]

    restaurant_names = {
        "Italian": ["La Dolce Vita", "Pasta Paradise", "Romano's", "Bella Notte"],
        "Chinese": ["Golden Dragon", "Jade Garden", "Beijing House", "Lotus Palace"],
        "Indian": ["Taj Mahal", "Spice Route", "Mumbai Masala", "Curry Corner"],
        "Mexican": ["El Mariachi", "Taco Fiesta", "Casa Mexico", "Aztec Grill"],
        "Japanese": ["Sakura Sushi", "Tokyo Bay", "Zen Garden", "Wasabi House"],
        "Thai": ["Thai Orchid", "Bangkok Street", "Lemongrass", "Silk Road"],
        "French": ["Le Petit Bistro", "Chez Pierre", "La Maison", "Café Paris"],
        "American": ["The Grill House", "Burger Republic", "Steakhouse 101", "Diner Deluxe"],
        "Mediterranean": ["Olive Grove", "Santorini", "Cyprus Taverna", "Aegean Blue"],
        "Korean": ["Seoul Kitchen", "Kimchi House", "BBQ Garden", "Gangnam Style"]
    }

    restaurants = []

    for i in range(num_restaurants):
        cuisine = random.choice(cuisines)
        city = random.choice(cities)

        name_pool = restaurant_names.get(cuisine, ["Restaurant"])
        base_name = random.choice(name_pool)
        name = f"{base_name} - {city}" if random.random() > 0.7 else base_name

        restaurant = {
            "id": str(uuid.uuid4()),
            "name": name,
            "location": {
                "address": f"{random.randint(100, 9999)} Main St",
                "city": city,
                "zipcode": f"{random.randint(10000, 99999)}",
                "coordinates": {
                    "lat": round(random.uniform(40.7, 40.8), 6),
                    "lng": round(random.uniform(-74.0, -73.9), 6)
                }
            },
            "cuisine_types": [cuisine] + ([random.choice(cuisines)] if random.random() > 0.7 else []),
            "price_range": random.choice(["$", "$$", "$$$", "$$$$"]),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "capacity": random.choice([30, 40, 50, 60, 80, 100, 120]),
            "features": random.sample(features_pool, k=random.randint(2, 5)),
            "ambiance": random.sample(ambiance_pool, k=random.randint(1, 3)),
            "opening_hours": {
                "monday": "11:00-22:00" if random.random() > 0.1 else "closed",
                "tuesday": "11:00-22:00",
                "wednesday": "11:00-22:00",
                "thursday": "11:00-22:00",
                "friday": "11:00-23:00",
                "saturday": "11:00-23:00",
                "sunday": "11:00-21:00" if random.random() > 0.2 else "closed"
            },
            "contact": {
                "phone": f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
                "email": f"info@{name.lower().replace(' ', '').replace('-', '')}.com"
            },
            "description": f"Experience authentic {cuisine} cuisine in a {', '.join(random.sample(ambiance_pool, 2))} atmosphere.",
            "popular_dishes": [f"{cuisine} Dish {i}" for i in range(1, 4)]
        }

        restaurants.append(restaurant)

    return restaurants

if __name__ == "__main__":
    restaurants = generate_restaurants(75)
    with open("restaurants.json", "w") as f:
        json.dump(restaurants, f, indent=2)
    print(f"Generated {len(restaurants)} restaurants")
