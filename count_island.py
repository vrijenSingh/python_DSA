from typing import List


def count_island(mat:List[List[int]])->int:
    count = 0
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j] == 1:
                dfs(i,j,mat)
                count = count+1
    return count


def dfs(r:int, c:int, mat:List[List[int]]):
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]
    if mat[r][c] == 1:
        mat[r][c] = -1
        for d in dirs:
            next_r, next_c = r+d[0], c+d[1]
            if is_with_in_bounds(next_r,next_c, mat) and mat[next_r][next_c] == 1:
                dfs(next_r, next_c,mat)
    
            
    

def is_with_in_bounds(r:int,c:int, mat:List[List[int]])->bool:
    return 0 <= r < len(mat) and 0 <= c < len(mat[0])


mat = [[1,1,0,0],
       [1,1,0,0],
       [1,1,1,1],
       [0,0,0,1]]
print(count_island(mat))