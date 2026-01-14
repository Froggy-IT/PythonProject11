print("1) Gaussian Elimination")

A = [
    [3, 1, -1, 5],
    [2, 4, 1, 11],
    [1, -1, 3, 6]
]

n = 3

for i in range(n):
    for j in range(i+1, n):
        factor = A[j][i] / A[i][i]
        for k in range(i, n+1):
            A[j][k] -= factor * A[i][k]

x = [0]*n
for i in range(n-1, -1, -1):
    s = A[i][n]
    for j in range(i+1, n):
        s -= A[i][j] * x[j]
    x[i] = s / A[i][i]

print("Solution:", x)

print("\n2) Gauss–Jordan")

M = [
    [1, 1, 1, 6],
    [2, 3, 1, 10],
    [1, -1, 2, 5]
]

rows = 3
cols = 4

for i in range(rows):
    pivot = M[i][i]
    for j in range(cols):
        M[i][j] /= pivot

    for k in range(rows):
        if k != i:
            factor = M[k][i]
            for j in range(cols):
                M[k][j] -= factor * M[i][j]

print("RREF Solution:")
for row in M:
    print(row)

print("\n3) Jacobi Method")

x = y = z = 0

for it in range(1, 4):
    x_new = (6 - y - z) / 4
    y_new = (7 - x - z) / 5
    z_new = (8 - x - y) / 6

    x, y, z = x_new, y_new, z_new
    print(f"Iteration {it}: x={x}, y={y}, z={z}")

print("\n4) Gauss-Seidel Method")

x = y = z = 0

for it in range(1, 4):
    x = (6 - y - z) / 4
    y = (7 - x - z) / 5
    z = (8 - x - y) / 6

    print(f"Iteration {it}: x={x}, y={y}, z={z}")
