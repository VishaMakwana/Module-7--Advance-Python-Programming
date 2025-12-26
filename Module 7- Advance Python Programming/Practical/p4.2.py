# Write a Python program to write multiple strings into a file.


file = open("output.txt", "w")  

file.write("Hello, this is line 1.\n")
file.write("Python file handling is easy!\n")
file.write("This is line 3 written into the file.\n")

file.close()   
