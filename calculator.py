def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    # BUG: Wrong logic, currently adds instead of multiplies
    return a + b

def divide(a, b):
    # BUG: No zero-division check
    return a / b

if __name__ == "__main__":
    print("Calculator Example:")
    print(multiply(3, 4))   # Should be 12, but outputs 7 (BUG)
    print(divide(5, 0))     # ZeroDivisionError (BUG)
