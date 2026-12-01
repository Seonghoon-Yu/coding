import sys
sys.setrecursionlimit(10**6)
n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

# k 이하 집들은 전부 물에 잠김.
# 각 K에 따른 안전 영역 개수
# 


max_area = 0
min_k = 100


block = [
    (1,0),
    (-1,0),
    (0,1),
    (0,-1)
]

def dfs(r,c):
    if visited[r][c] == True:
        return
    
    visited[r][c] = True
    
    for dr, dc in block:
        nr, nc = r+dr, c+dc

        if 0<=nr<n and 0<=nc<m and not visited[nr][nc] and grid[nr][nc] > k:
            dfs(nr,nc)
            visited[nr][nc] = True
    

for k in range(1, 101):
    area = 0
    visited = [[False] * m for _ in range(n)]

    for r in range(n):
        for c in range(m):

            if grid[r][c] <= k:
                visited[r][c] = True
            
            if grid[r][c] > k and not visited[r][c]:
                dfs(r, c)
                area += 1
    
    if max_area < area:
        max_area = max(max_area, area)
        min_k = k
    elif max_area == area:
        min_k = min(min_k, k) 

if max_area == 0:
    print(1, 0)
else:
    print(min_k, max_area)