# Create a function area_of_square(side: float) -> float that returns 
# the area of a square.

def area_of_square(side: float) -> float:
    total_area = side * side
    return total_area
print(area_of_square(5))


# Create a function area_of_rectangle(length: float, breadth: float) -> float that returns 
# the area of a rectangle.

def area_of_rectangle(length: float, breadth: float) -> float:
    total_area = length * breadth
    return total_area
print(area_of_rectangle(4,5))


# Create a function area_of_triangle(base: float, height: float) -> float that returns 
# the area of a triangle using the formula ½ × base × height.

def area_of_triangle(base: float, height: float) -> float:
    total_area = 0.5 * base * height
    return total_area
print(area_of_triangle(2,5))

# Create a function perimeter_of_square(side: float) -> float that returns 
# the perimeter of a square.

def perimeter_of_square(side: float) -> float:
    perimeter = 4 * side
    return perimeter
print(perimeter_of_square(3))


# Create a function perimeter_of_rectangle(length: float, breadth: float) -> float that returns 
# the perimeter of a rectangle.

def perimeter_of_rectangle(length: float, breadth: float) -> float:
    perimeter = 2 *(length+breadth)
    return perimeter
print(perimeter_of_rectangle(2,3))

# Create a function perimeter_of_triangle(side1: float, side2: float, side3: float) -> float 
# that returns the perimeter of a triangle.

def perimeter_of_triangle(side1: float, side2: float, side3: float) -> float:
    perimeter = side1 + side2 + side3
    return perimeter
print(perimeter_of_triangle(3,5,7))

# Create a function break_amount(amount: int) -> tuple[int, int, int] 
# that returns a three‑element tuple representing the count of 1000‑unit notes, 500‑unit notes, and the remaining change.

def break_amount(amount: int) -> tuple[int, int, int]:
    notes_1000 = amount // 1000
    remaining = amount % 1000
    notes_500 = remaining // 500
    change = remaining % 500
    return (notes_1000, notes_500, change)
print(break_amount(2500))

# Create a function convert_seconds(total_seconds: int) -> tuple[int, int, int] 
# that returns a tuple of hours, minutes, and seconds equivalent to the given total seconds.

def convert_seconds(total_seconds: int) -> tuple[int, int, int]:
    hours = total_seconds // 3600
    remaining = total_seconds % 3600
    minutes = remaining // 60
    seconds = remaining % 60
    return (hours, minutes, seconds)
print(convert_seconds(34567))


# Create a function sum_marks(maths: int, physics: int, chemistry: int) -> int 
# that returns the total of the three subject marks.

def sum_marks(maths: int, physics: int, chemistry: int) -> int:
    total = maths + physics + chemistry
    return total
print(sum_marks(85, 90, 95))


# Create a function average_marks(maths: int, physics: int, chemistry: int) -> float 
# that returns the average of the three marks rounded to two decimal places.

def average_marks(maths: int, physics: int, chemistry: int) -> float:
    average = (maths + physics + chemistry) / 3
    return round(average, 2)
print(average_marks(85, 90, 95))
