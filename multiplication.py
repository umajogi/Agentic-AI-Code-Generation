# Created by Future AI Engineer

def print_multiplication_table():
    try:
        # Get user input for the number
        number = int(input("Enter the number for the multiplication table: "))
        
        # Get user input for the range
        limit = int(input("How many rows should the table have? "))

        if limit < 0:
            print("Please enter a positive number for the range.")
            return

        print(f"\nMultiplication Table for {number}:")
        for i in range(1, limit + 1):
            result = number * i
            print(f"{number} x {i} = {result}")

    except ValueError:
        print("Invalid input! Please enter whole integers only.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
print_multiplication_table()

print("Execution Completed Successfully!")