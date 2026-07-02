def factorial(n):
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    try:
        num = int(input("Enter a non-negative integer: "))
        result = factorial(num)
        if result is None:
            print("Factorial is not defined for negative numbers.")
        else:
            print(f"The factorial of {num} is {result}.")
    except ValueError:
        print("Invalid input. Please enter a non-negative integer.")