n, m = map(int, input().split())
coins = list(map(int, input().split()))

# Please write your code here.

## dp[i] = i원을 만들기 위해 필요한 최소 동전 개수
## 

INF = float('inf')
dp = [INF] * (m+1)
dp[0] = 0 ## 0원은 0

for i in range(1, m+1):
    for coin in coins: ## i번 동전을 만들기 위해서 coin을 하나씩 꺼냄.
        if i >= coin: ## i가 coin 보다 크다면
            dp[i] = min(dp[i], dp[i-coin]+1) # coin 을 뺀거에서 +1

if dp[-1] == INF:
    print(-1)
else:
    print(dp[-1])