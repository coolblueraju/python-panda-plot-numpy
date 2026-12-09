# Chapter 12 example: use the walrus operator to assign inside an expression.
if (n := len([1, 2, 3, 4, 5])) > 3:
    print(f"List is too long ({n} elements, expected <= 3)")
