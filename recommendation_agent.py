def recommend_places(places, budget):

    recommended = []

    total = 0

    for place in places:

        if total + place["price"] <= budget:
            recommended.append(place)
            total += place["price"]

    return recommended