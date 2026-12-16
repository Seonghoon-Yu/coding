n = int(input())
red = []
blue = []

for _ in range(2 * n):
    r, b = map(int, input().split())
    red.append(r)
    blue.append(b)

# Please write your code here.

### DP에 i번 카드게임 진행, j개 레드카드 선택.
INF = float('inf')
dp = [[-INF] * (n+1) for _ in range(2*n+1)]
dp[0][0] = 0

for i in range(2*n):
    r, b = red[i], blue[i] # i번째 게임
    for j in range(n+1):
        if dp[i][j] == -INF:
            continue
        
        if j < n: ## red가 아직 n개 안뽑혔으면
            dp[i+1][j+1] = max(
                dp[i+1][j+1],
                dp[i][j] + r
            )

        if i - j < n: ## blue가 아직 n개 안뽑힘
            dp[i+1][j] = max(
                dp[i+1][j],
                dp[i][j] + b
            )

print(dp[2*n][n])