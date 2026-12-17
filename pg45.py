rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

A = []
B = []

print("Enter elements of first matrix:")
for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input())
        row.append(value)
    A.append(row)

print("Enter elements of second matrix:")
for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input())
        row.append(value)
    B.append(row)

C = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(A[i][j] + B[i][j])
    C.append(row)

print("Resultant Matrix:")
for i in range(rows):
    for j in range(cols):
        print(C[i][j], end=" ")
    print()
