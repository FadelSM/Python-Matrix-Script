import re

# Read input
n, m = map(int, input().split())
matrix = [input() for _ in range(n)]

# Read columns and concatenate
decoded = ''.join(''.join(matrix[i][j] for i in range(n)) for j in range(m))

# Replace non-alphanumeric chars between alphanumerics with a space
decoded = re.sub(r'(?<=\w)([^\w]+)(?=\w)', ' ', decoded)

print(decoded)
