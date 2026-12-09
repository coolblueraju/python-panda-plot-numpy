# Chapter 9 example: read a file line by line using readline() in a loop.
f = open("file.txt")

# The code below reads each line until the end of the file.
line = f.readline()
while (line != ""):
    print(line)
    line = f.readline()

f.close()