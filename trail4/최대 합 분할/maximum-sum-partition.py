n = int(input())
arr = list(map(int, input().split()))

total = sum(arr)

dp = [-1] * (total+1)
dp[0] = 0 # 차이를 index,로 값은 해당 차이에서 큰 value

for num in arr:
    new_dp = dp[:]
    for d in range(total+1):
        if dp[d] == -1: ## 저장 안된 값이면 skip
            continue

        ## 큰 값과 작은 값
        big = dp[d]
        small = big - d

        ## 현재 값을 big에 넣기
        new_big = big + num
        new_d = new_big - small # new_d = d + num
        new_dp[new_d] = max(new_dp[new_d], new_big)

        ### 현재 갓을 작은 group에 넣기
        new_small = small + num
        new_big = max(big, new_small)
        new_d = abs(big - new_small)
        new_dp[new_d] = max(new_big, new_dp[new_d])
        ### dp 갱신

    dp = new_dp

print(dp[0])




# total = sum(arr)

# # dp[d] = 두 그룹의 합의 차이가 d일 때
# #         더 큰 그룹의 최대 합
# dp = [-1] * (total+1)

# # 초기값
# dp[0] = 0


# for num in arr:

#     # 3. C 그룹에 넣는 경우
#     # 기존 상태 그대로 유지
#     new_dp = dp[:]

#     for d in range(total+1):

#         # 만들 수 없는 상태는 건너뛰기
#         if dp[d] == -1:
#             continue

#         # 기존 두 그룹의 합
#         big = dp[d]
#         small = big - d


#         # 1. 현재 숫자를 큰 그룹에 넣기
#         new_d = d + num
#         new_big = big + num

#         new_dp[new_d] = max(new_dp[new_d], new_big)


#         # 2. 현재 숫자를 작은 그룹에 넣기
#         new_d = abs(d-num)
#         new_big = max(big, small+num)

#         new_dp[new_d] = max(new_dp[new_d], new_big)


#     # 현재 숫자의 배치가 끝나면 DP 갱신
#     dp = new_dp


# # 두 그룹의 합의 차이가 0일 때 최대 합
# print(dp[0])