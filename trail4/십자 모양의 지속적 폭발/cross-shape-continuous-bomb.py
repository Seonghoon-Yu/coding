n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
commands = [int(input()) for _ in range(m)]

# Please write your code here.

# 터지고 중력

def gravity(grid):
    new_grid = [[0] * n for _ in range(n)]

    for c in range(n):
        write_r = n-1
        for r in range(n-1, -1, -1):
            if grid[r][c] != 0:
                new_grid[write_r][c] = grid[r][c]
                write_r -= 1
    
    grid = new_grid
    return grid


def explored(grid, c):
    block = [
        (1,0),
        (-1,0),
        (0,1),
        (0,-1)
    ]

    new_grid = [row[:] for row in grid]

    boomed = -1
    for r in range(n):
        if grid[r][c] != 0:
            boomed = grid[r][c]
            break

    if boomed == -1:
        return grid

    new_grid[r][c] = 0

    for dr, dc in block:
        for times in range(1, boomed):
            nr, nc = r + times * dr, c + times * dc
            if 0 <= nr < n and 0 <= nc < n:
                new_grid[nr][nc] = 0
    
    new_grid = gravity(new_grid)
    grid = new_grid
    return grid


for c in commands:
    c -= 1
    grid = explored(grid, c)
    
grid = gravity(grid)

for r in grid:
    print(*r)

     


