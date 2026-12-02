n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.


## 2차원 최대 증가 수열

# 이동은 점프, 점프 진행 시 항상 현재 위치에 적혀있는 수보다, 점프한 이후의 칸이 커야함.
# 점프는 현재에서 한칸이상 오른쪽 또는 아래.

## dp 배열 정의
dp = [[-1] * m for _ in range(n)]

## dp 초기값
dp[0][0] = 1


for r in range(n):
    for c in range(m):
        for i in range(n):
            for j in range(m):
                if r > i and c > j: # 점프 조건
                    if dp[i][j] == -1:
                        continue
                    if grid[r][c] > grid[i][j]: # 더 큰곳으로 점프
                        dp[r][c] = max(dp[r][c], dp[i][j]+1)

count = 0
for i in range(n):
    for j in range(m):
        c = dp[i][j]
        count = max(c,count)
print(count)