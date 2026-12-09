# Chapter 9 example: append text to an existing file without erasing its content.
st = "Hey Harry you are amazing"

f = open("myfile.txt", "a")
f.write(st)
f.close()