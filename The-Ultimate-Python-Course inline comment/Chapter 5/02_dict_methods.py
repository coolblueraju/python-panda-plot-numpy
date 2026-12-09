# Chapter 5 example: explore dictionary methods and key lookup behavior.
marks = {
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Harry"
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Harry": 99, "Renuka": 100})
# print(marks)

print(marks.get("Harry2"))  # safe lookup returns None when the key is missing
print(marks["Harry2"])  # direct lookup raises a KeyError if the key is missing