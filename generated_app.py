# Created by Future AI Engineer

try:
    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of columns: "))

    matrix = []
    print("Enter the elements row-wise:")
    for i in range(rows):
        row = []
        for j in range(cols):
            val = float(input(f"Element [{i}][{j}]: "))
            row.append(val)
        matrix.append(row)

    print("Matrix:")
    for row in matrix:
        print(row)

except Exception as e:
    print(f"An error occurred: {e}")

print("Execution Completed Successfully!")