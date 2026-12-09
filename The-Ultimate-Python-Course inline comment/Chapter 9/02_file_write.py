# Chapter 9 example: write a string to a file using write mode.
st = "Hey Harry you are amazing"

f = open("myfile.txt", "w")
f.write(st)
f.close()