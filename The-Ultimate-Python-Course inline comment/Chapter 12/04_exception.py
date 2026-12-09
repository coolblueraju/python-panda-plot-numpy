# Chapter 12 example: handle specific and general exceptions during input conversion.
try:
    a = int(input("Hey, Enter a number: "))
    print(a)
except ValueError as v:
    print("Heyyyy")
    print(v)
except Exception as e:
    print(e)

print("Thank You")