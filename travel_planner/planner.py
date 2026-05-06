# Knowledge base (simulating ontology)
places = {
    "Hyderabad": ["Charminar", "Golconda Fort", "Ramoji Film City"],
    "Goa": ["Baga Beach", "Fort Aguada", "Anjuna Beach"],
    "Delhi": ["Red Fort", "Qutub Minar", "India Gate"]
}

food = {
    "Hyderabad": ["Biryani", "Haleem"],
    "Goa": ["Seafood", "Prawn Curry"],
    "Delhi": ["Chaat", "Butter Chicken"]
}

cost = {
    "Hyderabad": 3000,
    "Goa": 7000,
    "Delhi": 5000
}


def plan_trip(city, budget, interest):
    if city not in places:
        return "City not available in database"

    trip = {}
    trip["City"] = city

    # Budget check
    if budget < cost[city]:
        trip["Status"] = "Budget too low"
        return trip

    # Select places based on interest
    if interest == "history":
        trip["Places"] = places[city][:2]
    elif interest == "fun":
        trip["Places"] = places[city][1:]
    else:
        trip["Places"] = places[city]

    trip["Food"] = food[city]
    trip["Estimated Cost"] = cost[city]

    return trip


# Test cases
if __name__ == "__main__":
    print(plan_trip("Hyderabad", 5000, "history"))
    print(plan_trip("Goa", 6000, "fun"))   # budget low case
