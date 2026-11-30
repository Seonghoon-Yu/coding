n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

## 폭탄 터질 위치 중심 적절하게 골라 -> 완전 탐색
## 상하좌우 인접한 격자끼리 적혀져 있는 정수가 최대.


def gravity(grid):
    new_grid = [[0] * n for _ in range(n)]

    for c in range(n):
        write_r = n-1
        for r in range(n-1, -1, -1):
            if grid[r][c] != 0:
                new_grid[write_r][c] = grid[r][c]
                write_r -= 1
    
    return new_grid


def explored(grid, r, c):

    block = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    new_grid = [row[:] for row in grid]

    boomed = new_grid[r][c]

    new_grid[r][c] = 0

    for dr, dc in block:
        for _ in range(1, boomed):
            nr, nc = r + _ * dr, c + _ * dc

            if 0<=nr<n and 0<= nc <n:
                new_grid[nr][nc] = 0

    return new_grid 


def check(grid):


    block = [
        # (1, 0),
        (-1, 0),
        (0, 1),
        # (0, -1)
    ]

    count = 0
    for r in range(n):
        for c in range(n):
            cur_val = grid[r][c]

            if cur_val == 0:
                continue

            for dr, dc in block:
                nr, nc = r+dr, c+dc
                
                if 0 <= nr < n and 0 <= nc < n:
                    n_val = grid[nr][nc]
                
                    if cur_val == n_val:
                        count += 1

    return count




answer = -100
for r in range(n):
    for c in range(n):
        count = 0

        new_grid = [row[:] for row in grid]

        new_grid = explored(new_grid, r, c)

        new_grid = gravity(new_grid)

        count = check(new_grid)

        answer = max(answer, count)

print(answer)