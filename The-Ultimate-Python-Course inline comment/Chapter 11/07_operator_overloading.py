# Chapter 11 example: overload the + operator for a custom class.
class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, num):
        return self.n + num.n

n = Number(1)
m = Number(2)

print(n + m)  # uses Number.__add__ to add custom objects

