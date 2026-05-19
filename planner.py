import json

from budget_agent import calculate_budget
from recommendation_agent import recommend_places
from schedule_agent import create_schedule


def load_data(file_path):

    with open(file_path, "r") as file:
        return json.load(file)


def plan_trip(city, days, budget):

    places = load_data("data/places.json")
    hotels = load_data("data/hotels.json")
    restaurants = load_data("data/restaurants.json")

    city_places = [
        p for p in places
        if p["city"].lower() == city.lower()
    ]

    city_hotels = [
        h for h in hotels
        if h["city"].lower() == city.lower()
    ]

    city_restaurants = [
        r for r in restaurants
        if r["city"].lower() == city.lower()
    ]

    selected_hotel = city_hotels[0]

    hotel_cost = selected_hotel["price_per_night"] * days

    food_cost = city_restaurants[0]["meal_price"] * days

    recommended_places = recommend_places(
        city_places,
        budget
    )

    activities_cost = sum(
        place["price"]
        for place in recommended_places
    )

    budget_result = calculate_budget(
        hotel_cost,
        food_cost,
        activities_cost
    )

    schedule = create_schedule(
        days,
        recommended_places
    )

    return {
        "hotel": selected_hotel,
        "places": recommended_places,
        "restaurants": city_restaurants,
        "schedule": schedule,
        "budget_details": budget_result,
        "budget": budget
    }