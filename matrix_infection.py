from typing import List
from collections import deque


def matrix_infection(mat:List[List[int]])->int:
    if mat is None:
        return -1
    
    sec = ones = 0
    queue = deque()
    dirs = [(-1,0),(1,0), (0,-1), (0,1)]
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j] == 2:
                queue.append((i,j))
            elif mat[i][j] == 1:
                ones += 1
    while queue and ones > 0:
        sec +=1
        for k in range(len(queue)):
            r, c = queue.popleft()

            for d in dirs:
                new_r, new_c = r + d[0], c + d[1]
                if with_in_bounds(new_r, new_c, mat) and mat[new_r][new_c] == 1:
                    mat[new_r][new_c] = 2
                    ones -=1 
                    queue.append((new_r, new_c))
    
    return sec if ones == 0 else -1

def with_in_bounds(r:int, c:int, mat:List[List[int]])->bool:
    return 0 <= r < len(mat) and 0 <= c < len(mat[0])

mat = [[2,1,1,0],
       [0,0,2,1],
       [0,2,1,0]]
print(matrix_infection(mat))