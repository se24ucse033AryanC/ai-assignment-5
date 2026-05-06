# Bayesian Network Example: Rain → Traffic

# Prior probability of rain
P_rain = 0.2

# Conditional probabilities
P_traffic_given_rain = 0.8
P_traffic_given_no_rain = 0.3


def probability_of_traffic():
    """
    Using Total Probability Law:
    P(Traffic) = P(Rain)*P(Traffic|Rain) + P(No Rain)*P(Traffic|No Rain)
    """
    return (P_rain * P_traffic_given_rain) + ((1 - P_rain) * P_traffic_given_no_rain)


# Test
if __name__ == "__main__":
    result = probability_of_traffic()
    print("Probability of Traffic:", result)
