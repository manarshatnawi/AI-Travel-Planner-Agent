def create_schedule(days, places):

    schedule = {}

    place_index = 0

    for day in range(1, days + 1):

        daily_places = []

        for _ in range(2):

            if place_index < len(places):
                daily_places.append(places[place_index]["name"])
                place_index += 1

        schedule[f"Day {day}"] = daily_places

    return schedule