def solve_circuit(A, B, C):
    return (A & B) | ((B & C) | ((A | C) & (not C)))
output = solve_circuit(1, 0, 1)
print(output)
