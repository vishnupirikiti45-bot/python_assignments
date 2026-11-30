# 1.Implement def fibonacci(n: int) -> List[int] 
# that returns the first n Fibonacci numbers using a while loop.

def fibonacci(n: int) -> List[int]:
    a = 0
    b = 1
    result = []

    for i in range(n):
        result.append(a)
        a, b = b, a + b

    return result

n = int(input("Enter a number: "))
print(fibonacci(n))


# 2.Write def sum_of_primes(limit: int) -> int 
# that computes the sum of all prime numbers less than limit with a 
# for loop and continue statements where appropriate.

def sum_of_primes(limit: int) -> int:
    total = 0

    for num in range(2, limit):
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                continue

        if is_prime:
            total += num

    return total

# limit = int(input("Enter a number: "))
# print("Sum of primes:", sum_of_primes(limit))

# 3.Create def transpose(matrix: List[List[int]]) -> List[List[int]] 
# that returns the transposed matrix using nested for loops.

def transpose(matrix):
    result = []

    if not matrix:
        return result

    for col in range(len(matrix[0])):
        new_row = []

        for row in range(len(matrix)):
            new_row.append(matrix[row][col])

        result.append(new_row)

    return result


# 4.Develop def pattern_triangle(height: int) -> List[str] 
# that produces a right‑aligned triangle of asterisks ('*') of the given height; 
# each line should be a string in the returned list. Use a single for loop with string multiplication.

def pattern_triangle(height):
    result = []

    for i in range(1, height + 1):
        result.append(" " * (height - i) + "*" * i)

    return result

height = int(input("enter a value : "))

print(pattern_triangle(height))

# 5.Write def find_duplicates(items: List[int]) -> Set[int] 
# that scans items and returns a set of values appearing more than once, employing a 
# for loop and a dictionary to track counts.

def find_duplicates(items):
    counts = {}
    duplicates = set()

    for item in items:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1

    for item in counts:
        if counts[item] > 1:
            duplicates.add(item)

    return duplicates


# Sample tests
if __name__ == "__main__":
    print("Fibonacci:", fibonacci(7))
    print("Sum of primes below 20:", sum_of_primes(20))
    print("Transpose:", transpose([[1, 2, 3], [4, 5, 6]]))
    print("Triangle:")
    for line in pattern_triangle(5):
        print(line)
    print("Duplicates:", find_duplicates([1, 2, 3, 2, 4, 1, 5, 2]))





















