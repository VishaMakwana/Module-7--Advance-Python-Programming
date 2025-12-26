import re

text = "Python is a powerful programming language"
word = "powerful"

result = re.search(word, text)

if result:
    print(f"'{word}' found at position:", result.start())
else:
    print(f"'{word}' not found")
