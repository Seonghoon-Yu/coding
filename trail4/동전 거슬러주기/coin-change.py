n, m = map(int, input().split())
coins = list(map(int, input().split()))

# Please write your code here.


'''
N개의 동전의 종류가 주어졌을 때, 금액 m을 거슬러 주기 위해 필요한 최소 동전의 수
여러번 사용 가능

1, 4, 5 -> 8
dp =

for i in range(m):
    for coin in coins:
        if dp[i-coin]:
            dp[i] = min(
                    dp[i],
                    dp[i-coin] + 1
                    )
        
'''
INF = float('inf')
dp = [INF] * (m+1)
dp[0] = 0

for i in range(1,m+1):
    for coin in coins:
        if i - coin < 0:
            continue
        if dp[i-coin] == INF:
            continue
        
        dp[i] = min(dp[i], dp[i-coin]+1)

if dp[m] == INF:
    print(-1)
else:
    print(dp[m])


