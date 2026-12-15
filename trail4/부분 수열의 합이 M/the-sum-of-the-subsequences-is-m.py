n, m = map(int, input().split())
A = list(map(int, input().split()))

# Please write your code here.

INF = float('inf')
dp = [INF] * (m+1)
dp[0] = 0

for arr in A:
    for i in range(m, arr-1,-1):
        dp[i] = min(dp[i-arr]+1, dp[i])

if dp[m] == INF:
    print(-1)
else:
    print(dp[m])