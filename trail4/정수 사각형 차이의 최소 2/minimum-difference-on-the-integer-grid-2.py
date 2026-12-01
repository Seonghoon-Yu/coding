n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.


### NxN, 0,0 시작, 오른쪽 혹은 밑, N,N 최댓값과 최솟값의 차이를 가장 작게


## dp 배열 정의
dp = [[0] * n for _ in range(n)]
### dp에 min과 max를 함께 저장하려고하면 길이 꼬일 수 있음. max만 저장하고 for 문으로 최솟감. 그 이하는 안지나감.

## 초깃값
dp[0][0] = grid[0][0]
for i in range(1,n):
    dp[i][0] = max(dp[i-1][0], grid[i][0])
    dp[0][i] = max(dp[0][i-1], grid[0][i])

block = [
    (1,0),
    (0,1)
]

## 점화식
##  dp[r][c] = max(min(dp[r-1][c], dp[r][c-1]), grid[r][c]

answer = float('inf')

nums = []
for r in range(n):
    for c in range(n):
        nums.append(grid[r][c])

nums.sort()

for low in nums:
    dp = [[float('inf')] * n for _ in range(n)]
    if grid[0][0] >= low:
        dp[0][0] = grid[0][0]

    for i in range(1,n):
        if grid[i][0] < low:
            continue
        if dp[i-1][0] != float('inf'):
            dp[i][0] = max(dp[i-1][0], grid[i][0])
            
    for i in range(1,n):
        if grid[0][i] < low:
            continue
        if dp[0][i-1] != float('inf'):
            dp[0][i] = max(dp[0][i-1], grid[0][i])




    for r in range(1, n):
        for c in range(1, n):
            if grid[r][c] >= low:
                prev = min(dp[r-1][c], dp[r][c-1])
                if prev == float('inf'):
                    continue
                dp[r][c] = max(prev, grid[r][c])
            
    
    
    last = dp[n-1][n-1]
    result = last - low
    # if result > 0:
    answer = min(answer, result)
    # print(dp)
print(answer)