n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

###### NxN 크기의 격자
## (1,1) 시작
## 오른쪽 혹은 밑
## N,N로 감.
## 최댓값과 최솟값의 차이를 가장 작게


## dp 배열
INF = float('inf')
dp = [[INF] * n for _ in range(n)]

## 초깃값
dp[0][0] = grid[0][0]
# for i in range(n):
#     dp[i][0] = max(dp[i-1][0], grid[i][0])
#     dp[0][i] = max(dp[0][i-1], grid[0][i])
## 점화식


## 구현
block = [
    (1,0),
    (0,1)
]


val_set = set()
for r in range(n):
    for c in range(n):
        val_set.add(grid[r][c])

val_set = sorted(val_set)

answer = INF
for low in val_set:
    dp = [[INF] * n for _ in range(n)]
    dp[0][0] = grid[0][0] if grid[0][0] >= low else INF
    for r in range(n):
        for c in range(n):
            if grid[r][c] < low:
                continue
            if dp[r-1][c] == INF and dp[r][c-1] == INF:
                continue
            prev = min(dp[r-1][c], dp[r][c-1])
            dp[r][c] = max(prev, grid[r][c])
    
    answer = min(dp[n-1][n-1] - low, answer)
print(answer)