# Chapter 9 example: read the entire contents of a file and print them.
# The file is opened in read mode and closed afterward.

'''
a = "a very long string with emails"

emails = []
3 seconds
'''

f = open("file.txt", "r")
data = f.read()
print(data)
f.close()