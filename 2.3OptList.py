# Operation on list
# create a list
numbers = [45,23,47,4,78]
print("Original List",numbers)

strings = "Python is best language"
print("Original   list:",strings)

# Access Elements
print("First Element:",numbers[0])
print("Last Element:",numbers[-1])

print("First String:",strings[0])
print("Last String :",strings[-1])

# Insert
numbers.append(100)
print("After Appending",numbers)
print("best".capitalize())
print("Original list",strings)

# Insert at specific position
numbers.insert(2,33)
print("After inserting 33 at index 2:",numbers)

# Delete an element
numbers.remove(100)
print("After Removing 100 :",numbers)

# update and elemnet
numbers[1] = 13
print("After updating second element to 13",numbers)

# Search for an element
if 30 in numbers:
    print("30 is present in the list.")
else:
    print("30 is not present in the list")

# length of the list
print("length of the list :",len(numbers))
