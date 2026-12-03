n, r, c = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

r -= 1
c -= 1



block = [
    (-1,0),
    (1,0),
    (0,-1),
    (0,1)
]

visited = []
while True:

    best_val = -1
    best_r = -1
    best_c = -1

    visited.append(grid[r][c])
    cur_val = grid[r][c]

    for dr, dc in block:
        nr, nc = r+dr, c+dc
        if 0<=nr<n and 0<=nc<n:
            next_val = grid[nr][nc]
            if cur_val < next_val:
                best_val = next_val
                best_r = nr
                best_c = nc

                break
    
    r = best_r
    c = best_c


    if best_val == -1:
        break

# print(visited)

print(*visited)