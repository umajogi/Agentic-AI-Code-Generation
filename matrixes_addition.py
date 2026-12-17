# Created by Future AI Engineer

def get_matrix(rows, cols):
    """Function to input a matrix from the user."""
    matrix = []
    print(f"Enter the elements row by row for a {rows}x{cols} matrix:")
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"Enter element at [{i}][{j}]: "))
            row.append(val)
        matrix.append(row)
    return matrix

# Get dimensions from user
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Input Matrix 1:")
matrix1 = get_matrix(rows, cols)

print("Input Matrix 2:")
matrix2 = get_matrix(rows, cols)

# Initialize result matrix
result = [[0 for _ in range(cols)] for _ in range(rows)]

# Add matrices
for i in range(rows):
    for j in range(cols):
        result[i][j] = matrix1[i][j] + matrix2[i][j]

# Display result
print("The sum of the two matrices is:")
for row in result:
    print(row)

print("Execution Completed Successfully!")