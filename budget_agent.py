def calculate_budget(hotel_cost, food_cost, activities_cost):

    total = hotel_cost + food_cost + activities_cost

    return {
        "hotel_cost": hotel_cost,
        "food_cost": food_cost,
        "activities_cost": activities_cost,
        "total_cost": total
    }