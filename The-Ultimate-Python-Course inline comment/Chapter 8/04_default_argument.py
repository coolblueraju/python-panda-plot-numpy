# Chapter 8 example: use a default argument value in a function definition.
def goodDay(name, ending="Thank you"):
    print(f"Good Day, {name}")
    print(ending)

goodDay("Harry", "Thanks")  # use explicit ending message
goodDay("Rohan")  # use the default ending message
