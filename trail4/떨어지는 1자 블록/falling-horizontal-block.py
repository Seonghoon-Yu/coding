n, m, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

###### 위에서부터 확인하면서 m 길이가 0 이면 안착
k -= 1

prev_r = 0
for r in range(n):
    possible = True
    for c in range(k, k+m):
        if grid[r][c] == 1:
            possible = False
    
    if not possible:
        break

    prev_r = r


for c in range(k, k+m):
    grid[prev_r][c] = 1


for row in grid:
    print(*row)


