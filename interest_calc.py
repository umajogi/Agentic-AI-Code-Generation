# Created by Future AI Engineer

def calculate_interest():
    try:
        # Get user input for principal, rate, and time
        principal = float(input("Enter the principal amount: "))
        rate = float(input("Enter the annual interest rate (in %): "))
        time = float(input("Enter the time period (in years): "))
        n = float(input("Enter number of times interest is compounded per year: "))

        # Simple Interest calculation: P * R * T / 100
        simple_interest = (principal * rate * time) / 100

        # Compound Interest calculation: P(1 + r/n)^(nt) - P
        # Using n for compounding frequency
        compound_interest = principal * ((1 + (rate / (100 * n)))**(n * time)) - principal

        print(f"\nSimple Interest: {simple_interest:.2f}")
        print(f"Compound Interest: {compound_interest:.2f}")

    except ValueError:
        print("Error: Please enter valid numeric values.")
    except ZeroDivisionError:
        print("Error: Compounding frequency cannot be zero.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculate_interest()
    print("Execution Completed Successfully!")