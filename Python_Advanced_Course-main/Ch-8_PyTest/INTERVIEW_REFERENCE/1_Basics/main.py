# Return a weather category based on the temperature boundary.
def weather_check(temp: float) -> str:
    if temp < 0:
        return "It's freezing outside!"       # Below 0 degrees
    elif temp < 15:
        return "It's a bit chilly."            # 0 through 14.999
    elif temp < 25:
        return "The weather is pleasant."      # 15 through 24.999
    else:
        return "It's hot outside!"             # 25 or above


# Script execution demonstrates the return value interactively.
if __name__ == "__main__":
    print(weather_check(10))
