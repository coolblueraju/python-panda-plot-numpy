# Chapter 7 example: use for/else to run a final block after loop completion.
l = [1, 7, 8]

for item in l:
    print(item)
else:
    print("done")  # executed after the loop finishes normally
