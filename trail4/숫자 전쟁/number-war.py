n = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

# Please write your code here.


## 카드 대결, 두 플레이어는 카드 비교, 자신 카드가 작으면 점수 얻고, 카드 버림. 둘다 못얻으면 버림
## 카드 버리기, 두 플레이어는 서로의 카드를 버림.

'''
dp[i][j] i번쨰턴, j개 카드 버림?
2n번까지 게임 진행 가능

dp[i][j] i번쨰 카드를 보고있고, j번쨰 카드를 보고 있음
'''
INF = float('inf')
dp = [[-INF] * (n+1) for _ in range(n + 1)]
dp[0][0] = 0

for i in range(n):
    for j in range(n): # n번 버리고도 상대방 플레이 가능
        if dp[i][j] == -INF:
            continue
        
        ### 카드 대결
        if A[i] > B[j]:
            dp[i][j+1] = max(
                dp[i][j+1],
                dp[i][j] + B[j]
            )
        if A[i] < B[j]:
            dp[i+1][j] = max(
                dp[i+1][j],
                dp[i][j]
            )

        ## 둘다 버리기
        dp[i+1][j+1] = max(
            dp[i+1][j+1],
            dp[i][j]
        )

# print(max(dp[n]))
# print(dp)
answer = -INF
for d in dp:
    answer = max(answer, max(d))
print(answer)
