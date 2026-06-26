def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    return


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

def update_dictionary(dct, key, value):
 if key in dct:
  print("The original", key, "is", dct[key])
  dct[key] = value #update the key value
  print("The new", key, "is", dct[key])

 else:
  dct[key] = value #Create and update a new key
  print("New Key called", key, "added.", "Value is", dct[key])

 return dct
 

new_dictionary=update_dictionary({}, "name", "Alice")
new_dictionary=update_dictionary({"age": 25}, "age", 26)

