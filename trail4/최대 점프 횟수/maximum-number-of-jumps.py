n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.


## dp 배열 정의
dp = [-1] * n

## 초깃값
dp[0] = 0


for i in range(n):
    for j in range(i):
        if arr[j] == 0:
            continue
        if dp[j] == -1:
            continue
        if arr[j] + j >= i:
            dp[i] = max(dp[j]+1, dp[i])

print(max(dp))