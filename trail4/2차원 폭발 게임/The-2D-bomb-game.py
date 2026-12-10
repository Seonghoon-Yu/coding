n, m, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

'''
1. explored

2. gravity

3. rotate

'''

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

def rotate(grid):
    '''
    1 2    3 1            00 -> 01, 01 -> 11
    3 4    4 2
    '''

    new_grid = [row[:] for row in grid]
    
    for r in range(n):
        for c in range(n):
            new_grid[c][n-r-1] = grid[r][c]

    grid = new_grid
    return grid



for _ in range(k+1):

    while True:
        explored = False
        for c in range(n):
            i = 0
            while i < n:
                if grid[i][c] == 0:
                    i+= 1
                    continue

                cur = grid[i][c]
                j = i+1

                while j < n and cur == grid[j][c]:
                    j += 1
                
                count = j-i

                if count >= m:
                    for r in range(i, j):
                        grid[r][c] = 0

                    explored = True
            
                i = j

        grid = gravity(grid)
            
        if not explored:
            break
        
    grid = rotate(grid)
    grid = gravity(grid)
        
count = 0
for r in range(n):
    for c in range(n):
        if grid[r][c] != 0:
            count +=1

print(count)