# Chapter 9 example: show both manual file handling and the safer with statement.
f = open("file.txt")
print(f.read())
f.close()

# The same file access using a with statement, which closes the file automatically.
with open("file.txt") as f:
    print(f.read())

# You don't have to explicitly close the file when using with.
