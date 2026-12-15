n = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

# Please write your code here.

## 매턴 두 플레이어는 남우의 점수가 최대가 되도록 협력하여 둘 중 하나를 선택
## 1. 카드 대결: 두 플레이어는 서로의 카드 비교, 만약 자신의 카드가 상대보다 작다면, 그 카드 점수 얻고, 카드 번호 작은 사람 카드 버림, 무승부시 둘다 버림
## 2. 카드 버리기: 두 플레이어는 서로의 카드를 버림. 게임은 한쪽 더미의 카드가 모두 소진될때까지 계속. 그때까지 얻은 점수의 합이 플레이어의 최종 점수
## 남우는 두번째 플레이어, 남우가 받을 수 있는 최고의 점수


dp = [[-1] * (n+1) for _ in range(n+1)]
dp[0][0] = 0

for i in range(n):
    for j in range(n):
        if dp[i][j] == -1:
            continue


        #### A > B
        if A[i] > B[j]: # B가 점수 얻음
            dp[i][j+1] = max(
                dp[i][j] + B[j],
                dp[i][j+1]
            )
        
        ## A < B
        if A[i] < B[j]:
            dp[i+1][j] = max(
                dp[i][j],
                dp[i+1][j]
            )

        ## 둘다 버리기
        dp[i+1][j+1] = max(
            dp[i+1][j+1],
            dp[i][j]
        )


answer = 0
for i in range(n+1):
    answer = max(dp[i][n], dp[n][i], answer)

print(answer)