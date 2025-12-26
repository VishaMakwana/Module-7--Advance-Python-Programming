# Write a Python program to open a file in write mode, write some text, and then close it


file = open("sample.txt", "w")

file.write("Hello, this is my first file write operation in Python!")

file.close()

print("Data written to file successfully.")
