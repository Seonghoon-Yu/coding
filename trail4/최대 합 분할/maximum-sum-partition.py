n = int(input())
arr = list(map(int, input().split()))

total = sum(arr)

# dp[d] = 두 그룹의 합의 차이가 d일 때
#         더 큰 그룹의 최대 합
dp = [-1] * (total+1)
dp[0] = 0


for num in arr:

    new_dp = dp[:]

    for d in range(total+1):

        if dp[d] == -1:
            continue

        big = dp[d]
        small = big - d

        # 1. 큰 그룹에 넣기
        new_d = d + num
        new_big = big + num

        new_dp[new_d] = max(new_dp[new_d], new_big)

        # 2. 작은 그룹에 넣기
        new_d = abs(d-num)
        new_big = max(big, small+num)

        new_dp[new_d] = max(new_dp[new_d], new_big)

        # 3. C 그룹에 넣기
        # new_dp = dp[:]에서 이미 처리됨

    dp = new_dp


print(dp[0])