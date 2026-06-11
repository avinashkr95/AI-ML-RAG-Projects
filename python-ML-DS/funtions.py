def greet():
    print("Hello")
    pass

greet()


def check_weather():
    temperature = 25
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")

# Use the function
check_weather()

def greet(name):
    print(f"Hello {name}")

greet("Dave")

def calculate_area(width, height):
    area = width * height
    return area

# Store the returned value
room_area = calculate_area(10, 12)
print(f"Room size: {room_area} sq ft")  # Room size: 120 sq ft

def simple_function():
    numbers = [1,2,3,4,5,6,7]
    first_number = numbers[0]
    last_number = numbers[-1]
    return first_number, last_number

f, l = simple_function()

print(f)
print(l)