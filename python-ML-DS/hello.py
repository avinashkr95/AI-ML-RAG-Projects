print("Hello world")

name="Alice"

name

long_dash = "_" * 30

len(long_dash)

name = "John"

print(f"my name is {name}")

temperature = 31
if temperature > 30:
    print("It's very hot!")
elif temperature > 25:
    print("It's hot!")
else:
    print("It's nice weather")


has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!!")
    else:
        print("Needs Supervision")
else:
    print("Please buy a ticket!")

for i in range(5):
    print(i)

for i in range(1,6):
    print(i)

for i in range(0, 10, 2):
    print(i)

#---------------------------------------------------------------

my_list = ["Alice", 25, age, True, has_ticket]

name = my_list[0]
age = my_list[1]
has_ticket = my_list[-1]

# Slicing
print(my_list[0:2])

print(my_list[1:])

print(my_list[:-1])

my_list[0] = "Dave"

my_list.append("Alice")

my_list.insert(1, "Monty")

my_list.remove("Alice")

print(len(my_list))

print(my_list.count("Dave")) ## number of occurance

print(my_list.index("Dave"))

my_list.sort()

my_list.reverse()

new_list = my_list.copy()


#---------------------------------------------------------------------

person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

person["age"]

person["name"] = "Dave"

person["license"] = True

del person["license"]

print(person.keys())

print(person.values())

print(person.items())

##Check key exits

if "name" in person:
    print("Valid")

person.update({"coutry": "USA", "job": "Engineer"}) ## Add multiple 


#------------------------------------------------------


# Empty set (careful!)
empty_set = set()  # NOT {} - that's a dict!

# Set with values - both ways work
numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "orange"])

# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)  # {85, 90, 92}


colors = {"red", "blue"}

# Add items
colors.add("green")
print(colors)  # {'red', 'blue', 'green'}

# Remove items
colors.remove("blue")    # Error if not found
colors.discard("yellow") # No error if not found

# Check membership
if "red" in colors:
    print("Red is available")


#==================================Prime Number====================
def isPrime(input_num):
    for i in range(2, input_num):
        if input_num % i == 0:
            return False

    return True


input_num = int(input("Enter a number: "))

if isPrime(input_num):
    print("Prime")
else:
    print("Not Prime")
    
    
#===============Another way(optimised) to check prime number===
num = 29

for i in range(2, int(num**0.5) + 1):
    if num % i == 0:
        print("Not Prime")
        break
else:
    print("Prime")
    
# =================find the largest number in a list========
numbers = [10, 25, 7, 99, 43]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number is:", largest)


#================factorial using recursion===================

def factorial(num):

    if num == 0 or num == 1:
        return 1

    return num * factorial(num - 1)


num = int(input("Enter a number: "))

print("Factorial is:", factorial(num))