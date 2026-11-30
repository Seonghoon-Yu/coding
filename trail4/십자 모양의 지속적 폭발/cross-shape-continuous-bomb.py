n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
commands = [int(input()) for _ in range(m)]



def explore(c):
    c -= 1

    new_grid = [row[:] for row in grid]
    
    block = [
        (1,0),
        (-1,0),
        (0,1),
        (0,-1)
    ]
    
    for r in range(n):
        if new_grid[r][c] != 0: ####### 만약 다 0 이라면?
            break

    new_grid[r][c] = 0
    for dr, dc in block:
        for times in range(1, grid[r][c]):
            nr, nc = r + (dr * (times)), c + (dc * (times))

            if 0 <= nr < n and 0 <= nc < n:
                new_grid[nr][nc] = 0
    
    return new_grid

def gravity():
    new_grid = [[0] * n for _ in range(n)]

    for c in range(n):
        write_r = n-1
        for r in range(n-1, -1, -1):
            if grid[r][c] != 0:
                new_grid[write_r][c] = grid[r][c]
                write_r -= 1

    return new_grid



# print(grid)
for selected_c in commands:
    grid = explore(selected_c)
    # print('explored',grid)
    grid = gravity()
    # print('gravity',grid)
for r in grid:
    print(*r)


