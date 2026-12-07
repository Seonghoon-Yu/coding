n, m, r, c = map(int, input().split())

# Please write your code here.
# 시간이 흐름에따라 4방향으로 폭발
# 1초에 한번씩 폭발하며, t초가 되면 t-1초에 폭탄이 있던 위치에서 상하좌우 4방향으로 거리 


#
r -= 1
c -= 1

grid = [[False] * n for _ in range(n)]

# 모든 폭탄 serch
# 폭탄들이 4방향으로 2t-1 만큼 떠어진곳에 폭탄 설치

grid[r][c] = True

block = [
    (1,0),
    (-1,0),
    (0,1),
    (0,-1)
]

for t in range(1, m+1):
    dist = 2 ** (t-1)
    new_grid = [row[:] for row in grid]
    for r in range(n):
        for c in range(n):
            if grid[r][c] == True:
                for dr, dc in block:
                    nr, nc = r+(dist*dr), c+(dist*dc)
                    if 0 <= nr < n and 0 <= nc < n:
                        new_grid[nr][nc] = True

    grid = new_grid
    # print(grid)
    # break

count = 0
for r in range(n):
    for c in range(n):
        if grid[r][c] == True:
            count += 1

print(count)
