
# String Slicing
# name = "MaqsoodAlam"
# shortname1 = name[-7]
# shortname2 = name[0:7]
# shortname3 = name[6]
# print(shortname1)
# print(shortname2)
# print(shortname3)

# Negative String Slicing

# name = "Maqsood"
# print(name[-6: -3])
# print(name[1:4])

# Slicing with skip value
# table = "Maqsood"
# print(table[1:7:2])

# Python String Functions
# 1. len() → length of string
# text = "Hell0 world"
# print(len(text)) #11

# 2. lower() → convert to lowercase
print("HELLO".lower()) #hello

# 3. upper() → convert to uppercase
print("hello".upper()) #HELLO

# 5. capitalize() → capitalize only the first letter
print("hello".capitalize())  #Python

# 4. title() → capitalize first letter of each word
print("hello world whatsapp".title()) #Hello World Whatsapp

# 6. strip() → remove spaces (or characters) from both ends
print("   hello   ".strip())   # hello

# 7. lstrip() and rstrip() → remove spaces from left/right
print("    hello".lstrip())   #hello
print("hello    ".rstrip())   #hello

# 8. find() → returns index of substring (or -1 if not found)
print("hello martin".find("martin"))  #6

# 9. replace() → replace a substring
print("I like  Java".replace("Java","Python")) #I like python

# 10. split() → split string into list
text = "apple,banana,mango,grapes"
print(text.split())

# 11. join() → join list into string
text = ["apple","banana","mango","grapes"]
print("-".join(text))

# 12. startswith() and endswith() → check prefix/suffix
print("MAQSOOD".lower().startswith("m"))
print("Maqsood".endswith("d")) #True

# 13. count() → count occurrences of substring
print("Banana".count("a"))  #3 Purpose: Counts how many times a substring appears.

# 14. isalnum() → check if all characters are letters/numbers
print("alam123456789".isalnum())  #True
print("alam 123456789".isalnum())  #False

# 15. isalpha() → check if only letters
print("martin123456".isalpha()) #False
print("martin".isalpha())        #True

# 16. isdigit() → check if only digits
print("123456789".isdigit()) #True

# 17. islower() and isupper()
print("hello".islower())
print("HELLO".isupper())

# 18. swapcase() → swap lowercase ↔ uppercase
print("Hello Martin".swapcase())

# 19. zfill(width) → pad with zeros
print("43".zfill(5))

# 20. format() and f-strings → insert values into string
name = "Maqsood"
age = 20
print("My name is {} and Im {} years old".format(name,age))
print(f"My name is {name} and Im {age} years old")