# Hash function implementations

# ******************* Remainder method based hash function **********************
# hash_function() = item % hash_table_size
# i.e.  Hash table size = 11
#       item = 54
#       How to calculate the hash:
#       a) 54 / 11 = 4.909
#       b) 11 * 4 = 44
#       c) 54 - 44 = 10
#       So the hash for 54 is 10

# Remainder Hash Function
def remainder_hash_function(value, hash_map_size): # I decided to deal with collisions using lists to host more than one value on the same hash map position  (i.e. 44 would create a collision)
    hash = value % hash_map_size
    return hash

# Preparing variables
my_list = [77, 44, 54, 26, 93, 17, 31]
my_hash_map = [[] for i in range(11)] # Use always prime numbers for hashmap size

# Insertion operation
for item in (my_list):
    hash = remainder_hash_function(item, len(my_hash_map))
    my_hash_map[hash].append(item)

# Visualize hash map
print my_hash_map

# Search operation
def is_item_in_hash_table(item, hash_table):
    result = remainder_hash_function(item, len(hash_table))
    for lst in hash_table:
        if item in lst:
            return True
    return False

# Search operation
print is_item_in_hash_table(77, my_hash_map)
print is_item_in_hash_table(44, my_hash_map)
print is_item_in_hash_table(43, my_hash_map)
print is_item_in_hash_table(31, my_hash_map)

# *******************************************************************************

# ******************* Folding method based hash function **********************
# i.e.  Hash table size = 11
#       item = 436-555-4601 (a phone number)
#       How to calculate the hash:
#       a) Divide the item into groups of 2 (43, 65, 55, 46, 01)
#       b) Now add them 43 + 65 + 55 + 46 + 01 = 210
#       c) Now use the reminder method as above 210 % 11 = 1
#       So the hash for 436-555-4601 is then 1
# If you want to go one step further you can reverse every other piece before the addition like so:
# 43 + 56 + 55 + 64 + 01 = 219  so now 219 % 11 = 10

# Folding Hash Function
def folding_based_hash_function(value, hash_map_size, digits):
    # Divide the item into groups of size equal to digits
    value_string = str(value)
    if len(value_string) % digits == 0:
        iterations = len(value_string) / digits
    else:
        iterations = len(value_string) / digits + 1
    my_list = []
    while iterations > 0:
        my_list.append(int(value_string[:digits]))
        value_string = value_string[digits:]
        iterations = iterations - 1
    # Add the items of the group
    total = 0
    for item in my_list:
        total = total + item
    # Calculate the hash
    result = total % hash_map_size

    return result

# Preparing variables
values = [4365554601, 2032127877]
my_hash_map1 = [[] for i in range(11)] # Use always prime numbers for hashmap size

# Insertion operation
for item in values:
    hash1 = folding_based_hash_function(item, len(my_hash_map1), 2)
    my_hash_map1[hash1].append(item)

# Visualize hash map
print my_hash_map1

# Search operation
print is_item_in_hash_table(2032127877, my_hash_map1)
print is_item_in_hash_table(2032127878, my_hash_map1)

# *******************************************************************************

# ******************* Mid-square method based hash function **********************
# i.e.  Hash table size = 11
#       item = 436-555-4601 (a phone number)
#       How to calculate the hash:
#       b) Square the item i.e. 43^2 = 1936 and so forth (make sure to square them all)
#       c) Extract the middle two digits i.e. 1936 -> (1) 93 (6) -> 93
#       d) Now use the reminder method as above 93 % 11 = 5
#       So the hash for 193 is then 5. Go ahead and do the same operation for all items

# This function performs hash function of values between 10 and 99

# Mid-Square Hash Function
def mid_square_based_hash_function(item, hash_table_size): # I decided to deal with collisions using lists to host more than one value on the same hash map position (i.e. 94 would create a collision)
    if item < 9 or item > 99:  # If item to be hashed isnt between 10 and 99
        return -1 # Exit the function
    squared_item = item * item
    item_string = str(squared_item)
    # Get the mid-digits of the squared value
    # a. if it is a number with odd digits and it has more digits than 2 (basically 3 digits) use the middle ones
    mid_digits = 0;
    if len(item_string) % 2 != 0 and len(item_string) > 2 and len(item_string) < 5:  # We have a 3 digits number, since we accept value between 10 and 99
        mid_digits = item_string[1:2:]
        mid_digits = int(mid_digits)
        result = mid_digits % hash_table_size
        return result
    # b. if it is a number with even digits and it has more digits than
    if len(item_string) % 2 == 0 and len(item_string) > 3 and len(item_string) < 6: # We have a 4 digits number, since we accept value between 10 and 99
        mid_digits = item_string[1:3:]
        mid_digits = int(mid_digits)
        result = mid_digits % hash_table_size
        return result

# Preparing variables
another_list = [1, 54, 26, 93, 17, 77, 31, 94]
my_hash_map2 = [[] for i in range(11)] # Use always prime numbers for hashmap size

# Insertion operation
for item in another_list:
    hash2 = mid_square_based_hash_function(item, len(my_hash_map2))
    if hash2 == -1:
        print "The value to be hashed must be between 10 and 99"
    else:
        my_hash_map2[hash2].append(item)

# Visualize hash map
print my_hash_map2

# Search operation
print is_item_in_hash_table(1, my_hash_map2)
print is_item_in_hash_table(93, my_hash_map2)
print is_item_in_hash_table(96, my_hash_map2)
print is_item_in_hash_table(94, my_hash_map2)