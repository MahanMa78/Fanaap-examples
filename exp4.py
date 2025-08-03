matrix = [
    [9 , 8, 7],
    [6 , 5, 4],
    [3 , 2, 1]
]

def diagonalSum(mat):
    primary = 0
    for i in range(len(mat)):
        primary += mat[i][i]
        
    return primary 

print(diagonalSum(matrix))