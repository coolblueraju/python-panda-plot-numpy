# Chapter 7 example: demonstrate break and continue inside loops.

for i in range(100):
    if (i == 34):
        break  # stop the loop completely when i equals 34
    print(i)

for i in range(100):
    if (i == 34):
        continue  # skip only this iteration and continue with the next one
    print(i)

