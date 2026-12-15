n, m = map(int, input().split())
coins = list(map(int, input().split()))

# Please write your code here.

# N개, M이 되도록 거슬러주는 방법 중 최대 동전.

dp = [-1] * (m+1)
dp[0] = 0

for i in range(1, m+1):
    for coin in coins:
        if i >= coin and dp[i-coin] != -1:
            dp[i] = max(dp[i-coin]+1, dp[i])

if dp[m] != 0:
    print(dp[m])
else:
    print(-1)
