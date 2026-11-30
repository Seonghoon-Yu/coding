n, m, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.


## 2차원 폭발 게임

## 각각의 열에 대하여 행 기준으로 연속으로 M개 이상 같은 숫자는 터짐.
# 그리고 밑으로 떨어짐.
# 쌍이라면 동시에 터짐.
# 그리고 중력
# 한번 터지면 시계 방향으로 회전, 중력, 그리고 다시 폭탄
# K번 반복
# K + 1 이후엔 터지고 중력



def gravity(grid):
    new_grid = [[0] * n for _ in range(n)]

    for c in range(n):
        write_r = n-1
        for r in range(n-1, -1, -1):
            if grid[r][c] != 0:
                new_grid[write_r][c] = grid[r][c]
                write_r -= 1
    
    return new_grid

def rotate(grid):
    '''
    1 2 3        0,0 -> 0,2        0,1 -> 1,2    0,2 -> 2,2
    4 5 6        1,0 -> 0,1        1,1 -> 1,1    1,2 -> 3,1
    7 8 9

    7 4 1
    8 5 2
    9 6 3
    '''

    new_grid = [row[:] for row in grid]

    for r in range(n):
        for c in range(n):
            new_grid[c][n-r-1] = grid[r][c]

    return new_grid


def explored():
    global grid



    while True:
        explored = False
        new_grid = [row[:] for row in grid]
        for c in range(n):
            i = 0


            while i < n:
                # 빈칸은 폭탄이 아님
                if grid[i][c] == 0:
                    i += 1
                    continue

                j = i + 1 # 0,1

                cur_val = grid[i][c]

                while j < n and cur_val == grid[j][c]:
                    j += 1

                if j -i >= m:

                    explored = True
                    for _ in range(i, j):
                        new_grid[_][c] = 0

                i = j

        if not explored:
            break

        new_grid=gravity(new_grid)
        grid = new_grid

    return grid



for _ in range(k):
    grid = explored()
    grid = rotate(grid)
    grid = gravity(grid)
    
grid = explored()


count = 0
for r in range(n):
    for c in range(n):
        if grid[r][c] != 0:
            count += 1

print(count)
