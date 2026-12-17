# Created by Future AI Engineer

def fibonacci(n):
    # Initialize the first two terms
    a, b = 0, 1
    count = 0

    # Check if the number of terms is valid
    if n <= 0:
        print("Please enter a positive integer.")
    elif n == 1:
        print(f"Fibonacci sequence up to {n} term: {a}")
    else:
        print("Fibonacci sequence:")
        while count < n:
            print(a, end=" ")
            nth = a + b
            # Update values
            a = b
            b = nth
            count += 1

# Generate first 10 numbers of the Fibonacci series
fibonacci(10)

print("\nExecution Completed Successfully!")