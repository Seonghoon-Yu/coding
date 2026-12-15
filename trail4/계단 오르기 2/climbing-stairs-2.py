n = int(input())
coins = [0] + list(map(int, input().split()))


## DP[I][j] = i층, j번 1번 이동
dp = [[-1] * 4 for _ in range(n+1)]
dp[0][0] = 0


for i in range(1, n+1): # i번쨰 층
    for j in range(4): # j 번째 한걸음
        ###### 1계단 올라가는 경우
        if i >= 1 and j >=1:
            ## 이전칸이 도달 가능한 경우
            if dp[i-1][j-1] != -1:
                dp[i][j] = max(
                    dp[i][j],
                    dp[i-1][j-1] + coins[i]
                )

        if i >= 2: ###### 2칸
            if dp[i-2][j] != -1:
                dp[i][j] = max(
                    dp[i][j],
                    dp[i-2][j] + coins[i]
                )
    

print(max(dp[n]))





















# # dp[i][j] = i층에 도착했을 때
# # 1계단 이동을 정확히 j번 사용한 최대 동전 개수

# dp = [[-1] * 4 for _ in range(n+1)]

# # 0층, 1계단 이동 0번, 동전 0개
# dp[0][0] = 0


# for i in range(1, n+1):  # 현재 도착할 층

#     for j in range(4):  # 사용한 1계단 이동 횟수

#         # 1. 한 계단 올라오는 경우
#         if i >= 1 and j >= 1:

#             # 이전 상태가 도달 가능한지 확인
#             if dp[i-1][j-1] != -1:

#                 dp[i][j] = max(
#                     dp[i][j],
#                     dp[i-1][j-1] + coins[i]
#                 )


#         # 2. 두 계단 올라오는 경우
#         if i >= 2:

#             # 이전 상태가 도달 가능한지 확인
#             if dp[i-2][j] != -1:

#                 dp[i][j] = max(
#                     dp[i][j],
#                     dp[i-2][j] + coins[i]
#                 )


# # 반드시 n층에 도착해야 함
# # 1계단 이동은 최대 3번까지 가능
# print(max(dp[n]))