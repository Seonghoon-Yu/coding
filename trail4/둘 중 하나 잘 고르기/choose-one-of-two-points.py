n = int(input())
cards = [tuple(map(int, input().split())) for _ in range(2*n)]

INF = float('inf')

# dp[i][j] = i개의 카드 쌍을 처리했을 때
# 빨간색 카드를 정확히 j개 선택한 최대 합


dp = [[-INF] * (n+1) for _ in range(2*n+1)]
dp[0][0] = 0


for i in range(2*n): ## i번 카드게임 진행
    red, blue = cards[i]
    for j in range(n+1): ## j번 red 카드를 뽑는 경우
        if dp[i][j] == -INF:
            continue
        
        ##
        if j < n: ## 아직 n개 추출 안함.
            dp[i+1][j+1] = max(
                dp[i][j] + red,
                dp[i+1][j+1]
            )
        
        if i-j < n: ## 블루
            dp[i+1][j] = max(
                dp[i][j] + blue,
                dp[i+1][j]
            )

        
print(dp[2*n][n])






























# dp = [[-INF] * (n+1) for _ in range(2*n+1)]

# # 초기값
# dp[0][0] = 0


# for i in range(2*n):
#     red, blue = cards[i]

#     for j in range(n+1):

#         if dp[i][j] == -INF:
#             continue

#         # 1. 빨간색 카드 선택
#         if j < n:
#             dp[i+1][j+1] = max(
#                 dp[i+1][j+1],
#                 dp[i][j] + red
#             )

#         # 2. 파란색 카드 선택
#         if i-j < n:
#             dp[i+1][j] = max(
#                 dp[i+1][j],
#                 dp[i][j] + blue
#             )


# print(dp[2*n][n])