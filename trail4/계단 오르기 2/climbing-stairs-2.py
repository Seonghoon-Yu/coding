n = int(input())
coin = [0] + list(map(int, input().split()))

# Please write your code here.
###
k = 3
INF = float('inf')
dp = [[-INF] * (k+1) for _ in range(n+1)]
dp[0][0] = 0

for i in range(n):
    for j in range(k+1):
        if dp[i][j] == -INF:
            continue

        ## 1계단 이동
        if j < k: # k보다 아래면
            dp[i+1][j+1] = max(
                dp[i+1][j+1],
                dp[i][j] + coin[i+1]
            )

        ## 2계단 이동
        if i + 2 <= n:
            dp[i+2][j] = max(
                dp[i+2][j],
                dp[i][j] + coin[i+2]
            )

print(max(dp[n]))
# print(answer)
